import os
import hashlib
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "")
use_mongo = False
logs_collection = None
stats_collection = None
users_collection = None

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

if MONGO_URI and MONGO_URI != "your_mongodb_connection_string_here":
    try:
        from pymongo import MongoClient
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
        client.admin.command("ping")
        db = client["neuroshift"]
        logs_collection = db["behavioral_logs"]
        stats_collection = db["user_stats"]
        users_collection = db["users"]
        use_mongo = True
        print("Connected to MongoDB successfully.")
    except Exception as e:
        print(f"MongoDB unavailable, using in-memory store: {e}")

MEMORY_USERS = {
    "demo@neuroshift.ai": {
        "name": "Alex (Demo Profile)",
        "email": "demo@neuroshift.ai",
        "password_hash": hash_password("demo1234"),
    }
}

MEMORY_STATS = {
    "demo@neuroshift.ai": {
        "streak_count": 3,
        "completed_habits": [
            {"title": "Physical Friction Barrier", "completed_at": datetime.utcnow().isoformat()}
        ]
    }
}

MEMORY_LOGS = [
    {
        "id": "seed-1",
        "user_email": "demo@neuroshift.ai",
        "habit_name": "Late-night doomscrolling",
        "habit_type": "break",
        "trigger_cue": "Finished studying and felt mentally drained",
        "emotion_state": "Stressed",
        "energy_level": 2,
        "location_context": "Bedroom / Bed",
        "time_window": "Night (9 PM - 1 AM)",
        "outcome_notes": "Scrolled for 45 mins before sleeping",
        "timestamp": (datetime.utcnow() - timedelta(days=2)).isoformat()
    },
    {
        "id": "seed-2",
        "user_email": "demo@neuroshift.ai",
        "habit_name": "Skipping afternoon coding block",
        "habit_type": "break",
        "trigger_cue": "Opened YouTube right after lunch",
        "emotion_state": "Tired",
        "energy_level": 2,
        "location_context": "Study Desk",
        "time_window": "Afternoon (12 PM - 5 PM)",
        "outcome_notes": "Lost 1 hour of deep work",
        "timestamp": (datetime.utcnow() - timedelta(days=1)).isoformat()
    },
    {
        "id": "seed-3",
        "user_email": "demo@neuroshift.ai",
        "habit_name": "Late-night doomscrolling",
        "habit_type": "break",
        "trigger_cue": "Anxious about upcoming project deadline",
        "emotion_state": "Stressed",
        "energy_level": 1,
        "location_context": "Bedroom / Bed",
        "time_window": "Night (9 PM - 1 AM)",
        "outcome_notes": "Checked phone repeatedly in bed",
        "timestamp": datetime.utcnow().isoformat()
    }
]