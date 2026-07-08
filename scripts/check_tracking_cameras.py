import asyncio
import json
from sqlalchemy import select
from app.database.postgres import AsyncSessionLocal
from app.database.models import AlertModel, CameraModel, TrackingSessionModel

async def check_data():
    async with AsyncSessionLocal() as db:
        # Check tracking sessions
        sessions = (await db.execute(select(TrackingSessionModel).order_by(TrackingSessionModel.id.desc()).limit(3))).scalars().all()
        for s in sessions:
            print(f"Session {s.id}: current_camera_id='{s.current_camera_id}'")
            
            # Check if this camera exists
            cam = (await db.execute(select(CameraModel).where(CameraModel.camera_id == s.current_camera_id))).scalars().first()
            if cam:
                print(f"  -> Camera EXISTS: {cam.camera_id} ({cam.camera_name})")
            else:
                print(f"  -> Camera MISSING in cameras table!")

if __name__ == "__main__":
    asyncio.run(check_data())
