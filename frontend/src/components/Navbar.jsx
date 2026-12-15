import { Brain, Activity, Flame } from "lucide-react";

export default function Navbar({ totalLogs, streakCount }) {
  return (
    <header className="navbar">
      <div className="nav-brand">
        <div className="logo-badge">
          <Brain size={20} />
        </div>
        <div>
          <h1>NeuroShift</h1>
          <span className="subtitle">Behavioural Intelligence &amp; Habit Transformation</span>
        </div>
      </div>
      <div className="nav-badges">
        <div className="nav-streak">
          <Flame size={16} />
          <span>{streakCount} Shifts Completed</span>
        </div>
        <div className="nav-status">
          <Activity size={16} />
          <span>{totalLogs} Patterns Analyzed</span>
        </div>
      </div>
    </header>
  );
}