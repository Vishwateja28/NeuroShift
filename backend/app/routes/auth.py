from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from app.database import (
    use_mongo,
    users_collection,
    stats_collection,
    MEMORY_USERS,
    MEMORY_STATS,
    hash_password,
)

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

class SignUpRequest(BaseModel):
    name: str
    email: EmailStr
    password: str

class SignInRequest(BaseModel):
    email: EmailStr
    password: str

@router.post("/signup")
def signup(payload: SignUpRequest):
    email = payload.email.lower().strip()
    if len(payload.password) < 6:
        raise HTTPException(status_code=400, detail="Password must be at least 6 characters.")

    if use_mongo:
        if users_collection.find_one({"email": email}):
            raise HTTPException(status_code=400, detail="Account already exists with this email.")
        users_collection.insert_one({
            "name": payload.name.strip(),
            "email": email,
            "password_hash": hash_password(payload.password),
        })
        stats_collection.update_one(
            {"_id": email},
            {"$setOnInsert": {"streak_count": 0, "completed_habits": []}},
            upsert=True,
        )
    else:
        if email in MEMORY_USERS:
            raise HTTPException(status_code=400, detail="Account already exists with this email.")
        MEMORY_USERS[email] = {
            "name": payload.name.strip(),
            "email": email,
            "password_hash": hash_password(payload.password),
        }
        MEMORY_STATS[email] = {"streak_count": 0, "completed_habits": []}

    return {"user": {"name": payload.name.strip(), "email": email}}

@router.post("/signin")
def signin(payload: SignInRequest):
    email = payload.email.lower().strip()
    pw_hash = hash_password(payload.password)

    if use_mongo:
        user = users_collection.find_one({"email": email})
        if not user or user.get("password_hash") != pw_hash:
            raise HTTPException(status_code=401, detail="Invalid email or password.")
        return {"user": {"name": user["name"], "email": user["email"]}}

    user = MEMORY_USERS.get(email)
    if not user or user["password_hash"] != pw_hash:
        raise HTTPException(status_code=401, detail="Invalid email or password.")
    return {"user": {"name": user["name"], "email": user["email"]}}

@router.post("/demo")
def demo_login():
    return {
        "user": {
            "name": "Alex (Demo Profile)",
            "email": "demo@neuroshift.ai"
        }
    }