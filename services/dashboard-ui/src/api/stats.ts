const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000'

export interface PublicStats {
  total_cameras: number
  total_face_scans: number
}

export async function fetchPublicStats(): Promise<PublicStats | null> {
  try {
    const res = await fetch(`${API_BASE_URL}/api/v1/dashboard/public-stats`)
    if (!res.ok) return null
    return (await res.json()) as PublicStats
  } catch {
    // API unreachable — LandingPage falls back to "—" gracefully
    return null
  }
}
