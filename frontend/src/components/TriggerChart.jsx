import { AlertTriangle, Clock, MapPin, Zap } from "lucide-react";

export default function TriggerChart({ patterns, logs }) {
  const breakdown = patterns?.emotion_breakdown || {};
  const total = patterns?.total_logs || 1;

  return (
    <div className="card analytics-card">
      <h2><AlertTriangle size={18} /> Detected Trigger Architecture</h2>
      <p className="insight-banner">{patterns?.insight_summary}</p>

      <div className="kpi-row">
        <div className="kpi">
          <span className="kpi-label">Dominant Emotion</span>
          <strong>{patterns?.top_trigger_emotion || "—"}</strong>
        </div>
        <div className="kpi">
          <span className="kpi-label"><Clock size={12} /> Peak Window</span>
          <strong>{patterns?.peak_time_window?.split(" ")[0] || "—"}</strong>
        </div>
        <div className="kpi">
          <span className="kpi-label"><MapPin size={12} /> Context</span>
          <strong>{patterns?.top_context || "—"}</strong>
        </div>
        <div className="kpi">
          <span className="kpi-label"><Zap size={12} /> Avg Energy</span>
          <strong>{patterns?.avg_energy || 0}/5</strong>
        </div>
      </div>

      <div className="bars-section">
        <h3>Emotional Trigger Frequency</h3>
        {Object.entries(breakdown).map(([emotion, count]) => {
          const pct = Math.round((count / total) * 100);
          return (
            <div key={emotion} className="bar-row">
              <span className="bar-label">{emotion}</span>
              <div className="bar-track">
                <div className="bar-fill" style={{ width: `${pct}%` }} />
              </div>
              <span className="bar-pct">{pct}%</span>
            </div>
          );
        })}
      </div>

      <div className="recent-logs">
        <h3>Recent Loops ({logs.length})</h3>
        <div className="log-list">
          {logs.slice().reverse().slice(0, 3).map((item) => (
            <div key={item.id} className="log-item">
              <span className="log-habit">{item.habit_name}</span>
              <span className="log-meta">{item.emotion_state} • {item.location_context}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}