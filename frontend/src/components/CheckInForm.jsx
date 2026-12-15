import { useState } from "react";
import { PlusCircle } from "lucide-react";

export default function CheckInForm({ onLogSubmit, submitting }) {
  const [form, setForm] = useState({
    habit_name: "",
    habit_type: "break",
    trigger_cue: "",
    emotion_state: "Stressed",
    energy_level: 3,
    location_context: "Study Desk",
    time_window: "Night (9 PM - 1 AM)",
  });

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!form.habit_name.trim() || !form.trigger_cue.trim()) return;
    onLogSubmit(form);
    setForm({ ...form, habit_name: "", trigger_cue: "" });
  };

  return (
    <form className="card check-in-card" onSubmit={handleSubmit}>
      <h2><PlusCircle size={18} /> 30-Sec Pattern Check-In</h2>

      <div className="form-row">
        <input
          type="text"
          placeholder="Habit loop (e.g., Late-night scrolling)"
          value={form.habit_name}
          onChange={(e) => setForm({ ...form, habit_name: e.target.value })}
          required
        />
        <select
          value={form.habit_type}
          onChange={(e) => setForm({ ...form, habit_type: e.target.value })}
        >
          <option value="break">Break Loop</option>
          <option value="build">Build Loop</option>
        </select>
      </div>

      <input
        type="text"
        placeholder="Immediate trigger cue (e.g., Finished coding, felt drained)"
        value={form.trigger_cue}
        onChange={(e) => setForm({ ...form, trigger_cue: e.target.value })}
        required
      />

      <div className="form-grid">
        <label>
          <span>Emotion State</span>
          <select
            value={form.emotion_state}
            onChange={(e) => setForm({ ...form, emotion_state: e.target.value })}
          >
            <option>Stressed</option>
            <option>Tired</option>
            <option>Bored</option>
            <option>Anxious</option>
            <option>Focused</option>
          </select>
        </label>

        <label>
          <span>Time Window</span>
          <select
            value={form.time_window}
            onChange={(e) => setForm({ ...form, time_window: e.target.value })}
          >
            <option>Morning (6 AM - 12 PM)</option>
            <option>Afternoon (12 PM - 5 PM)</option>
            <option>Evening (5 PM - 9 PM)</option>
            <option>Night (9 PM - 1 AM)</option>
          </select>
        </label>

        <label>
          <span>Context</span>
          <select
            value={form.location_context}
            onChange={(e) => setForm({ ...form, location_context: e.target.value })}
          >
            <option>Study Desk</option>
            <option>Bedroom / Bed</option>
            <option>Commute / Outside</option>
            <option>Living Room</option>
          </select>
        </label>

        <label>
          <span>Energy ({form.energy_level}/5)</span>
          <input
            type="range"
            min="1"
            max="5"
            value={form.energy_level}
            onChange={(e) => setForm({ ...form, energy_level: Number(e.target.value) })}
          />
        </label>
      </div>

      <button type="submit" className="primary-btn" disabled={submitting}>
        {submitting ? "Analyzing..." : "Log & Recalibrate AI"}
      </button>
    </form>
  );
}