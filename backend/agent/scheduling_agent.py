import json, os
from datetime import datetime, timedelta
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data")
SCHEDULE_FILE = os.path.join(DATA_PATH, "doctor_schedule.json")

class SchedulingAgent:
    def __init__(self):
        pass

    def start_conversation(self, user_text: str):
        # Very small stateful mock - ask for appointment type and date preference
        return {"message":"Sure — what type of appointment (consultation, followup, physical, specialist) and what date would you prefer? Example: 'consultation on 2025-11-10 afternoon'."}

    def suggest_slots(self, appointment_type: str, date: str):
        # call availability tool (simple reader)
        from backend.api.calendly_integration import availability
        return availability(date=date, appointment_type=appointment_type)