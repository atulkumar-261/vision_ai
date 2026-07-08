from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import desc, select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import AlertModel, CameraModel, TrackingSessionModel, TrackingTransitionModel
from app.websocket.ws_manager import ws_manager
from app.database.redis_cache import redis_manager


async def get_active_sessions_for_person(db: AsyncSession, person_id: int) -> list[TrackingSessionModel]:
    result = await db.execute(
        select(TrackingSessionModel)
        .where(
            TrackingSessionModel.person_id == person_id,
            TrackingSessionModel.status == "active",
        )
        .order_by(desc(TrackingSessionModel.started_at))
    )
    return list(result.scalars().all())


async def update_tracking_for_detection(
    db: AsyncSession,
    person_id: int,
    camera_id: str,
    confidence: float | None = None,
    detected_at: datetime | None = None,
    bbox: list[int] | None = None,
) -> None:
    sessions = await get_active_sessions_for_person(db, person_id)
    if not sessions:
        return

    detected_at = detected_at or datetime.now(timezone.utc)
    if detected_at.tzinfo is None:
        detected_at = detected_at.replace(tzinfo=timezone.utc)

    camera_result = await db.execute(select(CameraModel).where(CameraModel.camera_id == camera_id))
    camera = camera_result.scalars().first()
    updated_sessions: list[tuple[TrackingSessionModel, bool]] = []

    for session in sessions:
        last_detection_at = session.last_detection_at
        if last_detection_at and last_detection_at.tzinfo is None:
            last_detection_at = last_detection_at.replace(tzinfo=timezone.utc)
        if last_detection_at and detected_at < last_detection_at:
            continue

        camera_changed = session.current_camera_id != camera_id
        
        # --- INTELLIGENT CAMERA SWITCHING ---
        should_switch = True
        if camera_changed and last_detection_at:
            time_diff = (detected_at - last_detection_at).total_seconds()
            if time_diff <= 1.5:
                # Simultaneous detection (< 1.5s difference). Compare confidence.
                if confidence is not None:
                    cached_state = await redis_manager.get_cache(f"ai:tracking_state:{session.id}")
                    if cached_state and isinstance(cached_state, dict):
                        cached_conf = cached_state.get("confidence", 0.0)
                        # Require a 5% higher confidence to switch, to prevent rapid flickering
                        if confidence <= cached_conf + 0.05:
                            should_switch = False

        if not should_switch:
            continue

        should_log = camera_changed or session.last_detection_at is None

        session.current_camera_id = camera_id
        session.last_detection_at = detected_at

        # Save current state to Redis for future comparison
        if confidence is not None:
            await redis_manager.set_cache(
                f"ai:tracking_state:{session.id}", 
                {"camera_id": camera_id, "confidence": confidence}, 
                expire_seconds=5
            )

        if should_log:
            db.add(
                TrackingTransitionModel(
                    session_id=session.id,
                    person_id=person_id,
                    camera_id=camera_id,
                    confidence=confidence,
                    detected_at=detected_at,
                )
            )

        updated_sessions.append((session, camera_changed))

    if not updated_sessions:
        return

    await db.commit()

    for session, camera_changed in updated_sessions:
        await ws_manager.broadcast(
            {
                "type": "TRACKING_UPDATED",
                "data": {
                    "session_id": session.id,
                    "alert_id": session.alert_id,
                    "person_id": person_id,
                    "camera_id": camera_id,
                    "confidence": confidence,
                    "detected_at": detected_at.isoformat(),
                    "camera_changed": camera_changed,
                    "camera_name": camera.camera_name if camera else None,
                    "camera_location": camera.location if camera else None,
                    "bbox": bbox,
                },
            }
        )


async def stop_tracking_for_alert(
    db: AsyncSession,
    alert_id: int,
    reason: str,
) -> str:
    result = await db.execute(
        select(TrackingSessionModel).where(
            TrackingSessionModel.alert_id == alert_id,
            TrackingSessionModel.status == "active",
        )
    )
    sessions = result.scalars().all()
    if not sessions:
        return ""

    history_log = ""
    ended_at = datetime.now(timezone.utc)
    for session in sessions:
        session.status = "ended"
        session.ended_at = ended_at
        session.ended_reason = reason
        
        # Compile history for evidence notes
        transitions = (await db.execute(
            select(TrackingTransitionModel)
            .where(TrackingTransitionModel.session_id == session.id)
            .order_by(TrackingTransitionModel.detected_at)
        )).scalars().all()
        
        if transitions:
            history_log += f"\n\n--- Tracking Movement History ---\n"
            for t in transitions:
                time_str = t.detected_at.strftime("%Y-%m-%d %H:%M:%S UTC")
                history_log += f"• {time_str} - Camera: {t.camera_id}\n"
            
            # Clear history so it disappears from the Track Page
            await db.execute(delete(TrackingTransitionModel).where(TrackingTransitionModel.session_id == session.id))

    await db.commit()

    for session in sessions:
        await ws_manager.broadcast(
            {
                "type": "TRACKING_ENDED",
                "data": {
                    "session_id": session.id,
                    "alert_id": session.alert_id,
                    "person_id": session.person_id,
                    "reason": reason,
                    "ended_at": ended_at.isoformat(),
                },
            }
        )

    return history_log


async def stop_tracking_for_alert_model(
    db: AsyncSession,
    alert: AlertModel,
    reason: str,
) -> str:
    return await stop_tracking_for_alert(db, alert.id, reason)
