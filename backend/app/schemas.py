from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class BehavioralLogCreate(BaseModel):
    habit_name: str = Field(..., example="Late-night doomscrolling")
    habit_type: str = Field(..., example="break")  # "break" or "build"
    trigger_cue: str = Field(..., example="Feeling overwhelmed after studying")
    emotion_state: str = Field(..., example="Stressed")  # Stressed, Bored, Tired, Anxious, Focused
    energy_level: int = Field(..., ge=1, le=5, example=2)
    location_context: str = Field(..., example="Bedroom / Bed")
    time_window: str = Field(..., example="Night (9 PM - 1 AM)")
    outcome_notes: Optional[str] = None

class BehavioralLogResponse(BehavioralLogCreate):
    id: str
    timestamp: datetime

class MicroHabitFeedback(BaseModel):
    habit_id: str
    completed: bool
    difficulty_rating: str  # "too_hard", "just_right", "too_easy"