const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export async function signUpUser(name, email, password) {
  const res = await fetch(`${API_BASE}/api/auth/signup`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, email, password }),
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.detail || "Sign up failed");
  return data;
}

export async function signInUser(email, password) {
  const res = await fetch(`${API_BASE}/api/auth/signin`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.detail || "Sign in failed");
  return data;
}

export async function demoLogin() {
  const res = await fetch(`${API_BASE}/api/auth/demo`, { method: "POST" });
  if (!res.ok) throw new Error("Demo login failed");
  return res.json();
}

export async function fetchLogs(userEmail) {
  const res = await fetch(`${API_BASE}/api/logs/?user_email=${encodeURIComponent(userEmail)}`);
  if (!res.ok) throw new Error("Failed to fetch behavioral logs");
  return res.json();
}

export async function createLog(logData, userEmail) {
  const res = await fetch(`${API_BASE}/api/logs/?user_email=${encodeURIComponent(userEmail)}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(logData),
  });
  if (!res.ok) throw new Error("Failed to save check-in");
  return res.json();
}

export async function fetchInsights(userEmail, feedback = "") {
  const params = new URLSearchParams({ user_email: userEmail });
  if (feedback) params.set("feedback", feedback);
  const res = await fetch(`${API_BASE}/api/insights/?${params.toString()}`);
  if (!res.ok) throw new Error("Failed to fetch behavioral insights");
  return res.json();
}

export async function completeMicroHabit(habitTitle, userEmail) {
  const res = await fetch(`${API_BASE}/api/insights/complete`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ habit_title: habitTitle, user_email: userEmail }),
  });
  if (!res.ok) throw new Error("Failed to record habit completion");
  return res.json();
}