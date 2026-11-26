import { useEffect, useState } from "react";

const API = import.meta.env.VITE_API_URL || "http://localhost:8000";

const CARDS = [
  ["events_total", "Events"],
  ["alerts_active", "Active alerts"],
  ["incidents_open", "Open incidents"],
  ["blocked_ips", "Blocked IPs"],
  ["isolated_hosts", "Isolated hosts"],
];

export default function App() {
  const [stats, setStats] = useState(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    fetch(`${API}/api/dashboard/statistics`)
      .then((r) => r.json())
      .then(setStats)
      .catch(() => setError(true));
  }, []);

  return (
    <div className="min-h-screen bg-slate-900 text-slate-100 p-8">
      <h1 className="text-2xl font-bold mb-6">INSOC-DT — SOC Dashboard</h1>
      {error && <p className="text-red-400">Cannot reach the backend API.</p>}
      <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
        {CARDS.map(([key, label]) => (
          <div key={key} className="rounded-xl bg-slate-800 p-4">
            <div className="text-sm text-slate-400">{label}</div>
            <div className="text-3xl font-semibold">{stats ? stats[key] : "–"}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
