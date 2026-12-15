from collections import Counter
from typing import List, Dict, Any

def analyze_behavioral_patterns(logs: List[Dict[str, Any]]) -> Dict[str, Any]:
    if not logs:
        return {
            "total_logs": 0,
            "top_trigger_emotion": None,
            "peak_time_window": None,
            "top_context": None,
            "avg_energy": 0,
            "insight_summary": "Log your first behavioral check-in to unlock trigger pattern detection."
        }

    emotions = Counter(log.get("emotion_state", "Neutral") for log in logs)
    time_windows = Counter(log.get("time_window", "Unknown") for log in logs)
    contexts = Counter(log.get("location_context", "Unknown") for log in logs)
    avg_energy = round(sum(log.get("energy_level", 3) for log in logs) / len(logs), 1)

    top_emotion, emotion_count = emotions.most_common(1)[0]
    peak_time, time_count = time_windows.most_common(1)[0]
    top_context, _ = contexts.most_common(1)[0]

    emotion_pct = round((emotion_count / len(logs)) * 100)

    return {
        "total_logs": len(logs),
        "top_trigger_emotion": top_emotion,
        "peak_time_window": peak_time,
        "top_context": top_context,
        "avg_energy": avg_energy,
        "emotion_breakdown": dict(emotions),
        "time_breakdown": dict(time_windows),
        "insight_summary": (
            f"{emotion_pct}% of your logged habit loops occur when feeling {top_emotion.lower()}, "
            f"peaking during {peak_time} in {top_context}."
        )
    }