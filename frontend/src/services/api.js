const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export async function fetchLogs() {
  const res = await fetch(`${API_BASE}/api/logs/`);
  if (!res.ok) throw new Error("Failed to fetch behavioral logs");
  return res.json();
}

export async function createLog(logData) {
  const res = await fetch(`${API_BASE}/api/logs/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(logData),
  });
  if (!res.ok) throw new Error("Failed to save check-in");
  return res.json();
}

export async function fetchInsights(feedback = "") {
  const query = feedback ? `?feedback=${encodeURIComponent(feedback)}` : "";
  const res = await fetch(`${API_BASE}/api/insights/${query}`);
  if (!res.ok) throw new Error("Failed to fetch behavioral insights");
  return res.json();
}

export async function completeMicroHabit(habitTitle) {
  const res = await fetch(`${API_BASE}/api/insights/complete`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ habit_title: habitTitle }),
  });
  if (!res.ok) throw new Error("Failed to record habit completion");
  return res.json();
}