import { useEffect, useState } from "react";
import { fetchLogs, createLog, fetchInsights } from "../services/api";
import Navbar from "../components/Navbar";
import CheckInForm from "../components/CheckInForm";
import TriggerChart from "../components/TriggerChart";
import MicroHabitCard from "../components/MicroHabitCard";

export default function Dashboard() {
  const [logs, setLogs] = useState([]);
  const [patterns, setPatterns] = useState(null);
  const [microHabits, setMicroHabits] = useState([]);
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

  return (
    <div className="app-shell">
      <Navbar totalLogs={logs.length} />
      <main className="dashboard-grid">
        <CheckInForm onLogSubmit={handleLogSubmit} submitting={submitting} />
        <TriggerChart patterns={patterns} logs={logs} />
        <MicroHabitCard
          habits={microHabits}
          onCalibrate={(fb) => loadData(fb)}
          loading={loading}
        />
      </main>
    </div>
  );
}