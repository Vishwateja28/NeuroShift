from fastapi import APIRouter, Query
from pydantic import BaseModel
from datetime import datetime
from app.database import use_mongo, logs_collection, stats_collection, MEMORY_LOGS, MEMORY_STATS
from app.services.pattern_engine import analyze_behavioral_patterns
from app.services.ai_coach import generate_micro_habits

router = APIRouter(prefix="/api/insights", tags=["Behavioral Intelligence"])

class HabitCompleteRequest(BaseModel):
    habit_title: str
    user_email: str = "demo@neuroshift.ai"

def get_current_stats(user_email: str):
    if use_mongo:
        doc = stats_collection.find_one({"_id": user_email})
        if not doc:
            doc = {"_id": user_email, "streak_count": 0, "completed_habits": []}
            stats_collection.insert_one(doc)
        return {"streak_count": doc.get("streak_count", 0), "completed_habits": doc.get("completed_habits", [])}
    return MEMORY_STATS.setdefault(user_email, {"streak_count": 0, "completed_habits": []})

@router.get("/")
def get_behavioral_insights(
    user_email: str = Query(default="demo@neuroshift.ai"),
    feedback: str = Query(default="", description="Optional difficulty calibration"),
):
    if use_mongo:
        logs = list(logs_collection.find({"user_email": user_email}, {"_id": 0}))
    else:
        logs = [log for log in MEMORY_LOGS if log.get("user_email") == user_email]

    patterns = analyze_behavioral_patterns(logs)
    micro_habits = generate_micro_habits(patterns, logs, feedback_note=feedback)
    stats = get_current_stats(user_email)

    return {
        "patterns": patterns,
        "micro_habits": micro_habits,
        "stats": stats
    }

@router.post("/complete")
def complete_micro_habit(payload: HabitCompleteRequest):
    entry = {
        "title": payload.habit_title,
        "completed_at": datetime.utcnow().isoformat()
    }
    if use_mongo:
        stats_collection.update_one(
            {"_id": payload.user_email},
            {"$inc": {"streak_count": 1}, "$push": {"completed_habits": entry}},
            upsert=True
        )
    else:
        user_stats = MEMORY_STATS.setdefault(payload.user_email, {"streak_count": 0, "completed_habits": []})
        user_stats["streak_count"] += 1
        user_stats["completed_habits"].append(entry)

    return {"message": "Micro-habit shift completed!", "stats": get_current_stats(payload.user_email)}