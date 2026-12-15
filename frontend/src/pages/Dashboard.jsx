import { useEffect, useState } from "react";
import { fetchLogs, createLog, fetchInsights, completeMicroHabit } from "../services/api";
import Navbar from "../components/Navbar";
import CheckInForm from "../components/CheckInForm";
import TriggerChart from "../components/TriggerChart";
import MicroHabitCard from "../components/MicroHabitCard";

export default function Dashboard() {
  const [logs, setLogs] = useState([]);
  const [patterns, setPatterns] = useState(null);
  const [microHabits, setMicroHabits] = useState([]);
  const [streakCount, setStreakCount] = useState(0);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);

  const loadData = async (feedback = "") => {
    setLoading(true);
    try {
      const [logsRes, insightsRes] = await Promise.all([
        fetchLogs(),
        fetchInsights(feedback),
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
    loadData();
  }, []);

  const handleLogSubmit = async (formData) => {
    setSubmitting(true);
    try {
      await createLog(formData);
      await loadData();
    } catch (err) {
      console.error(err);
    } finally {
      setSubmitting(false);
    }
  };

  const handleCompleteHabit = async (habitTitle) => {
    try {
      const res = await completeMicroHabit(habitTitle);
      if (res.stats) {
        setStreakCount(res.stats.streak_count);
      }
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="app-shell">
      <Navbar totalLogs={logs.length} streakCount={streakCount} />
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