import { useState, useEffect } from 'react'
import Globe from "@/components/Globe";
import { fetchPublicStats } from "@/api/stats";

interface LandingPageProps {
  theme?: 'light' | 'dark';
}

function formatCount(n: number): string {
  if (n >= 1_000_000) return `${(n / 1_000_000).toFixed(1)}M`
  if (n >= 1_000) return `${(n / 1_000).toFixed(1)}K`
  return n.toLocaleString()
}

export default function LandingPage({ theme = 'light' }: LandingPageProps) {
  const isDark = theme === 'dark';
  const [stats, setStats] = useState<{ cameras: string; scans: string } | null>(null);

  useEffect(() => {
    fetchPublicStats().then((data) => {
      if (!data) return;
      setStats({
        cameras: data.total_cameras.toLocaleString(),
        scans: formatCount(data.total_face_scans),
      });
    });
  }, []);

  return (
    <main className="flex-1 max-w-7xl mx-auto px-8 pt-12 pb-24 grid grid-cols-1 lg:grid-cols-2 gap-12 items-center w-full">
      <div className="flex flex-col justify-center pr-0 lg:pr-12 mt-12 lg:mt-0">
        <h1 className={`text-5xl lg:text-6xl font-extrabold leading-[1.1] mb-6 tracking-tight ${isDark ? 'text-white' : 'text-slate-900'}`}>
          Secure transit networks with precision.
        </h1>
        <p className={`text-lg mb-8 max-w-md leading-relaxed ${isDark ? 'text-slate-300' : 'text-slate-600'}`}>
          Join leading railway authorities who rely on our centralized microservices for fast, real-time facial recognition and threat orchestration.
        </p>
        <div className="flex gap-16 mt-16">
          <div>
            <div className={`text-3xl font-bold mb-1 ${isDark ? 'text-white' : 'text-slate-900'}`}>
              {stats
                ? stats.cameras
                : <span className={`animate-pulse ${isDark ? 'text-slate-600' : 'text-slate-300'}`}>—</span>
              }
            </div>
            <div className={`text-sm font-medium ${isDark ? 'text-slate-400' : 'text-slate-500'}`}>Active Camera Nodes</div>
          </div>
          <div>
            <div className={`text-3xl font-bold mb-1 ${isDark ? 'text-white' : 'text-slate-900'}`}>
              {stats
                ? stats.scans
                : <span className={`animate-pulse ${isDark ? 'text-slate-600' : 'text-slate-300'}`}>—</span>
              }
            </div>
            <div className={`text-sm font-medium ${isDark ? 'text-slate-400' : 'text-slate-500'}`}>Total Face Scans</div>
          </div>
        </div>

        <div className={`mt-16 border-t pt-8 flex items-center gap-4 ${isDark ? 'border-slate-700' : 'border-slate-200'}`}>
          <span className={`text-xs font-bold uppercase tracking-wider ${isDark ? 'text-slate-500' : 'text-slate-400'}`}>Trusted By</span>
          <span className={`text-base font-semibold ${isDark ? 'text-slate-300' : 'text-slate-600'}`}>
            Indian Railways
          </span>
        </div>
      </div>

      {/* Globe + caption */}
      <div className="flex flex-col items-center justify-center mt-12 lg:mt-0 w-full gap-4">
        <div className="w-full h-[520px]">
          <Globe className="w-full h-full" />
        </div>
        <p className={`text-xl font-semibold tracking-wide text-center w-full ${isDark ? 'text-slate-300' : 'text-slate-500'}`}>
          Centralized identity tracking globally.
        </p>
      </div>
    </main>
  )
}
