import { Sparkles, RefreshCw } from "lucide-react";

export default function MicroHabitCard({ habits, onCalibrate, loading }) {
  return (
    <div className="card habits-card">
      <div className="habits-header">
        <h2><Sparkles size={18} /> Adaptive Micro-Habit Protocols</h2>
        <div className="calibrate-group">
          <button
            className="chip-btn"
            disabled={loading}
            onClick={() => onCalibrate("Make the micro-habits even smaller (under 60 seconds), previous ones felt too hard")}
          >
            Too Hard
          </button>
          <button
            className="chip-btn"
            disabled={loading}
            onClick={() => onCalibrate("Increase challenge slightly, user mastered current 2-minute shifts")}
          >
            Level Up
          </button>
          <button
            className="chip-btn icon-only"
            disabled={loading}
            title="Regenerate"
            onClick={() => onCalibrate("")}
          >
            <RefreshCw size={14} className={loading ? "spin" : ""} />
          </button>
        </div>
      </div>

      <div className="habit-stack">
        {habits.map((h, idx) => (
          <div key={idx} className="habit-item">
            <div className="habit-top">
              <strong>{h.title}</strong>
              <span className="mechanism-tag">{h.mechanism}</span>
            </div>
            <p className="anchor-text"><strong>Cue Anchor:</strong> {h.trigger_anchor}</p>
            <p className="action-text">{h.two_minute_action}</p>
          </div>
        ))}
      </div>
    </div>
  );
}