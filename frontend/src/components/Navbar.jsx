import { Brain, Activity, Flame, LogOut } from "lucide-react";

export default function Navbar({ user, totalLogs, streakCount, onLogout }) {
  return (
    <header className="navbar">
      <div className="nav-brand">
        <div className="logo-badge">
          <Brain size={20} />
        </div>
        <div>
          <h1>NeuroShift</h1>
          <span className="subtitle">Signed in as {user?.name}</span>
        </div>
      </div>
      <div className="nav-badges">
        <div className="nav-streak">
          <Flame size={16} />
          <span>{streakCount} Shifts</span>
        </div>
        <div className="nav-status">
          <Activity size={16} />
          <span>{totalLogs} Patterns</span>
        </div>
        <button className="logout-btn" onClick={onLogout} title="Sign Out">
          <LogOut size={15} />
          <span>Logout</span>
        </button>
      </div>
    </header>
  );
}