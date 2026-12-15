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
            - Calibration Directive: {feedback_note or "Standard 2-minute neuroplasticity shift"}

            Generate exactly 3 hyper-specific, micro-habit shifts grounded in neuroplasticity 
            (e.g., habit stacking, friction design, dopamine substitution, implementation intentions).
            Return ONLY valid JSON as a list of objects with keys:
            "title", "mechanism", "two_minute_action", "trigger_anchor"
            """
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
            )
            cleaned = response.text.strip().removeprefix("```json").removesuffix("```").strip()
            return json.loads(cleaned)
        except Exception as e:
            print(f"Gemini fallback triggered: {e}")

    note_lower = feedback_note.lower()
    if "too hard" in note_lower or "60 seconds" in note_lower:
        return [
            {
                "title": "30-Second Physiological Sigh",
                "mechanism": "Autonomic Downregulation (Zero Friction)",
                "trigger_anchor": f"The instant you feel {top_emotion.lower()} in {top_context}",
                "two_minute_action": "Take two sharp inhales through the nose and one long exhale through the mouth—repeat 3 times."
            },
            {
                "title": "Single-Tab Lockdown",
                "mechanism": "Micro-Cue Disruption",
                "trigger_anchor": f"During {peak_time} before opening distracting apps",
                "two_minute_action": "Close every browser tab except one blank note and write a 5-word intention."
            },
            {
                "title": "Screen Flip Rule",
                "mechanism": "Visual Trigger Removal",
                "trigger_anchor": f"Right before starting '{latest_habit}'",
                "two_minute_action": "Turn your phone face-down on silent for just 60 seconds while standing up."
            }
        ]

    if "level up" in note_lower or "mastered" in note_lower:
        return [
            {
                "title": "15-Minute Deep Focus Sprint",
                "mechanism": "Myelination & Progressive Overload",
                "trigger_anchor": f"After completing your 2-minute trigger reset in {top_context}",
                "two_minute_action": "Set a 15-minute countdown timer and execute one uninterrupted sprint on your highest-priority task."
            },
            {
                "title": "Implementation Intention Contract",
                "mechanism": "Prefrontal Pre-Commitment",
                "trigger_anchor": f"30 minutes before {peak_time} begins",
                "two_minute_action": "Write down: 'If I feel " + top_emotion.lower() + ", then I will immediately switch to a 5-minute walk.'"
            },
            {
                "title": "Environment Re-Architecture",
                "mechanism": "Default Choice Engineering",
                "trigger_anchor": f"Upon entering {top_context}",
                "two_minute_action": "Leave your study/work tools open on the desk and store your phone in another room until morning."
            }
        ]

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