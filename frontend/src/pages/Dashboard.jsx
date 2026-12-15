import { useEffect, useState } from "react";
import { fetchLogs, createLog, fetchInsights, completeMicroHabit } from "../services/api";
import Navbar from "../components/Navbar";
import CheckInForm from "../components/CheckInForm";
import TriggerChart from "../components/TriggerChart";
import MicroHabitCard from "../components/MicroHabitCard";
import AuthModal from "../components/AuthModal";

export default function Dashboard() {
  const [user, setUser] = useState(() => {
    const saved = localStorage.getItem("neuroshift_user");
    return saved ? JSON.parse(saved) : null;
  });
  const [logs, setLogs] = useState([]);
  const [patterns, setPatterns] = useState(null);
  const [microHabits, setMicroHabits] = useState([]);
  const [streakCount, setStreakCount] = useState(0);
  const [loading, setLoading] = useState(false);
  const [submitting, setSubmitting] = useState(false);

  const handleAuthenticated = (userData) => {
    localStorage.setItem("neuroshift_user", JSON.stringify(userData));
    setUser(userData);
  };

  const handleLogout = () => {
    localStorage.removeItem("neuroshift_user");
    setUser(null);
    setLogs([]);
    setPatterns(null);
    setMicroHabits([]);
  };

  const loadData = async (feedback = "") => {
    if (!user?.email) return;
    setLoading(true);
    try {
      const [logsRes, insightsRes] = await Promise.all([
        fetchLogs(user.email),
        fetchInsights(user.email, feedback),
      ]);
      setLogs(logsRes.logs || []);
      setPatterns(insightsRes.patterns || null);
      setMicroHabits(insightsRes.micro_habits || []);
      setStreakCount(insightsRes.stats?.streak_count ?? 0);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (user?.email) {
      loadData();
    }
  }, [user]);

  const handleLogSubmit = async (formData) => {
    if (!user?.email) return;
    setSubmitting(true);
    try {
      await createLog(formData, user.email);
      await loadData();
    } catch (err) {
      console.error(err);
    } finally {
      setSubmitting(false);
    }
  };

  const handleCompleteHabit = async (habitTitle) => {
    if (!user?.email) return;
    try {
      const res = await completeMicroHabit(habitTitle, user.email);
      if (res.stats) {
        setStreakCount(res.stats.streak_count);
      }
    } catch (err) {
      console.error(err);
    }
  };

  if (!user) {
    return <AuthModal onAuthenticated={handleAuthenticated} />;
  }

  return (
    <div className="app-shell">
      <Navbar
        user={user}
        totalLogs={logs.length}
        streakCount={streakCount}
        onLogout={handleLogout}
      />
      <main className="dashboard-grid">
        <CheckInForm onLogSubmit={handleLogSubmit} submitting={submitting} />
        <TriggerChart patterns={patterns} logs={logs} />
        <MicroHabitCard
          habits={microHabits}
          onCalibrate={(fb) => loadData(fb)}
          onCompleteHabit={handleCompleteHabit}
          loading={loading}
        />
      </main>
    </div>
  );
}