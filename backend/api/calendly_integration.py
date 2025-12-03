from fastapi import APIRouter, HTTPException
from typing import List
from backend.models.schemas import BookingRequest
import json, os
router = APIRouter()

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data")
SCHEDULE_PATH = os.path.join(DATA_DIR, "doctor_schedule.json")

def _load_schedule():
    with open(SCHEDULE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

@router.get("/availability")
def availability(date: str, appointment_type: str):
    """
    Mock endpoint that returns available time slots for a date.
    """
    schedule = _load_schedule()
    slots = [
        {"start_time": "09:00", "end_time": "09:30", "available": True},
        {"start_time": "09:30", "end_time": "10:00", "available": False},
        {"start_time": "10:00", "end_time": "10:30", "available": True},
        {"start_time": "14:00", "end_time": "14:30", "available": True},
    ]
    return {"date": date, "available_slots": slots}

@router.post("/book")
def book(req: BookingRequest):
    """
    Mock booking: returns a confirmation payload.
    Replace with Calendly POST /scheduled_events in production.
    """
    confirmation = {
        "booking_id": "APPT-{}".format(req.date.replace("-", "")),
        "status": "confirmed",
        "confirmation_code": "MOCK-"+req.start_time.replace(":", "")
    }
    return confirmation
