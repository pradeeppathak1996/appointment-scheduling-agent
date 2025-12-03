import requests, os
from typing import List
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data")

class AvailabilityTool:
    def __init__(self):
        self.cal_api = os.environ.get("CALENDLY_API_URL")
    def get_availability(self, date: str, appointment_type: str):
        schedule_path = os.path.join(DATA_DIR, "doctor_schedule.json")
        try:
            with open(schedule_path, "r", encoding="utf-8") as f:
                schedule = f.read()
        except:
            schedule = "{}"
        slots = [
            {"start_time": "09:00", "end_time": "09:30", "available": True},
            {"start_time": "10:00", "end_time": "10:30", "available": True},
            {"start_time": "14:00", "end_time": "14:30", "available": True},
        ]
        return slots
