from fastapi import APIRouter, Query
from app.database import use_mongo, logs_collection, MEMORY_LOGS
from app.services.pattern_engine import analyze_behavioral_patterns
from app.services.ai_coach import generate_micro_habits

router = APIRouter(prefix="/api/insights", tags=["Behavioral Intelligence"])

@router.get("/")
def get_behavioral_insights(feedback: str = Query(default="", description="Optional difficulty calibration")):
    if use_mongo:
        logs = list(logs_collection.find({}, {"_id": 0}))
    else:
        logs = MEMORY_LOGS

    patterns = analyze_behavioral_patterns(logs)
    micro_habits = generate_micro_habits(patterns, logs, feedback_note=feedback)

    return {
        "patterns": patterns,
        "micro_habits": micro_habits
    }