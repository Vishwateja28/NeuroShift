from fastapi import APIRouter, Query
from pydantic import BaseModel
from datetime import datetime
from app.database import use_mongo, logs_collection, stats_collection, MEMORY_LOGS, MEMORY_STATS
from app.services.pattern_engine import analyze_behavioral_patterns
from app.services.ai_coach import generate_micro_habits

router = APIRouter(prefix="/api/insights", tags=["Behavioral Intelligence"])

class HabitCompleteRequest(BaseModel):
    habit_title: str

def get_current_stats():
    if use_mongo:
        doc = stats_collection.find_one({"_id": "default_user"})
        if not doc:
            doc = {"_id": "default_user", "streak_count": 0, "completed_habits": []}
            stats_collection.insert_one(doc)
        return {"streak_count": doc.get("streak_count", 0), "completed_habits": doc.get("completed_habits", [])}
    return MEMORY_STATS

@router.get("/")
def get_behavioral_insights(feedback: str = Query(default="", description="Optional difficulty calibration")):
    if use_mongo:
        logs = list(logs_collection.find({}, {"_id": 0}))
    else:
        logs = MEMORY_LOGS

    patterns = analyze_behavioral_patterns(logs)
    micro_habits = generate_micro_habits(patterns, logs, feedback_note=feedback)
    stats = get_current_stats()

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
            {"_id": "default_user"},
            {"$inc": {"streak_count": 1}, "$push": {"completed_habits": entry}},
            upsert=True
        )
    else:
        MEMORY_STATS["streak_count"] += 1
        MEMORY_STATS["completed_habits"].append(entry)

    return {"message": "Micro-habit shift completed!", "stats": get_current_stats()}