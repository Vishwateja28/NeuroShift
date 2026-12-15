import os
import json
from typing import Dict, Any, List
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

def generate_micro_habits(patterns: Dict[str, Any], recent_logs: List[Dict[str, Any]], feedback_note: str = "") -> List[Dict[str, str]]:
    top_emotion = patterns.get("top_trigger_emotion") or "Stressed"
    peak_time = patterns.get("peak_time_window") or "Night (9 PM - 1 AM)"
    top_context = patterns.get("top_context") or "Bedroom / Bed"
    latest_habit = recent_logs[-1]["habit_name"] if recent_logs else "Procrastination"

    if GEMINI_API_KEY and GEMINI_API_KEY != "your_gemini_api_key_here":
        try:
            from google import genai
            client = genai.Client(api_key=GEMINI_API_KEY)
            prompt = f"""
            You are NeuroShift, an AI behavioral neuroscientist and habit coach.
            User's Behavioral Pattern Summary:
            - Primary Habit Loop: {latest_habit}
            - Dominant Trigger Emotion: {top_emotion}
            - Peak Vulnerability Window: {peak_time}
            - Primary Context: {top_context}
            - User Difficulty Feedback: {feedback_note or "None yet"}

            Generate exactly 3 hyper-specific, 2-minute micro-habit shifts grounded in neuroplasticity 
            (e.g., habit stacking, friction design, dopamine substitution, implementation intentions).
            Return ONLY valid JSON as a list of objects with keys:
            "title", "mechanism", "two_minute_action", "trigger_anchor"
            """
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            cleaned = response.text.strip().removeprefix("```json").removesuffix("```").strip()
            return json.loads(cleaned)
        except Exception as e:
            print(f"Gemini fallback triggered: {e}")

    # Adaptive fallback recommendations if API key is not set yet
    return [
        {
            "title": "Physical Friction Barrier",
            "mechanism": "Environment Design & Cue Disruption",
            "trigger_anchor": f"When entering {top_context} during {peak_time}",
            "two_minute_action": "Place your phone on a charger across the room and set a 2-minute breathing timer before sitting down."
        },
        {
            "title": "The 120-Second Brain Dump",
            "mechanism": "Cognitive Offloading (Prefrontal Regulation)",
            "trigger_anchor": f"The moment you feel {top_emotion.lower()}",
            "two_minute_action": "Write down the single next physical step of your task on a sticky note—no full planning allowed."
        },
        {
            "title": "Dopamine Bridge Swap",
            "mechanism": "Habit Substitution Loop",
            "trigger_anchor": f"Right before starting '{latest_habit}'",
            "two_minute_action": "Drink a full glass of cold water and do 10 slow shoulder rolls to reset nervous system arousal."
        }
    ]