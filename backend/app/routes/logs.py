from fastapi import APIRouter
from datetime import datetime
import uuid
from app.schemas import BehavioralLogCreate
from app.database import use_mongo, logs_collection, MEMORY_LOGS

router = APIRouter(prefix="/api/logs", tags=["Behavioral Logs"])

@router.get("/")
def get_logs():
    if use_mongo:
        docs = list(logs_collection.find({}, {"_id": 0}))
        return {"logs": docs}
    return {"logs": MEMORY_LOGS}

@router.post("/")
def create_log(log: BehavioralLogCreate):
    entry = log.model_dump()
    entry["id"] = str(uuid.uuid4())[:8]
    entry["timestamp"] = datetime.utcnow().isoformat()

    if use_mongo:
        logs_collection.insert_one(entry.copy())
    else:
        MEMORY_LOGS.append(entry)

    return {"message": "Behavioral check-in recorded", "log": entry}