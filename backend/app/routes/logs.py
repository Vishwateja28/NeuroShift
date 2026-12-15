from fastapi import APIRouter, Query
from datetime import datetime
import uuid
from app.schemas import BehavioralLogCreate
from app.database import use_mongo, logs_collection, MEMORY_LOGS

router = APIRouter(prefix="/api/logs", tags=["Behavioral Logs"])

@router.get("/")
def get_logs(user_email: str = Query(default="demo@neuroshift.ai")):
    if use_mongo:
        docs = list(logs_collection.find({"user_email": user_email}, {"_id": 0}))
        return {"logs": docs}
    user_logs = [log for log in MEMORY_LOGS if log.get("user_email") == user_email]
    return {"logs": user_logs}

@router.post("/")
def create_log(log: BehavioralLogCreate, user_email: str = Query(default="demo@neuroshift.ai")):
    entry = log.model_dump()
    entry["id"] = str(uuid.uuid4())[:8]
    entry["user_email"] = user_email
    entry["timestamp"] = datetime.utcnow().isoformat()

    if use_mongo:
        logs_collection.insert_one(entry.copy())
    else:
        MEMORY_LOGS.append(entry)

    return {"message": "Behavioral check-in recorded", "log": entry}