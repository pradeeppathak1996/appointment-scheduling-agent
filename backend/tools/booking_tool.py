import requests, os
from backend.models.schemas import BookingRequest

class BookingTool:
    def __init__(self):
        self.cal_api = os.environ.get("CALENDLY_API_URL") 
    def book(self, info: dict):
        confirmation = {
            "booking_id": "MOCK-" + info.get("date", "nodate").replace("-", ""),
            "status": "confirmed",
            "confirmation_code": "MOCK-"+info.get("start_time", "").replace(":", "")
        }
        return confirmation
