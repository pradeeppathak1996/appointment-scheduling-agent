import os
from typing import Dict, Any
from backend.rag.faq_rag import FAQRAG
from backend.tools.availability_tool import AvailabilityTool
from backend.tools.booking_tool import BookingTool
from backend.agent.prompts import SYSTEM_PROMPT

class SchedulingAgent:
    def __init__(self):
        self.rag = FAQRAG()
        self.av_tool = AvailabilityTool()
        self.book_tool = BookingTool()
        self.state = {}

    def handle_message(self, message: str, context: Dict[str, Any]):
        msg_lower = message.lower()
        if any(q in msg_lower for q in ["insurance", "parking", "hours", "covid", "cancel"]):
            faq = self.rag.query(message)
            return {"type": "faq", "answer": faq}
        if "book" in msg_lower or "appointment" in msg_lower or "see the doctor" in msg_lower:
            return {"type": "ask", "question": "Sure — what type of appointment would you like (consultation/followup/physical/specialist)?"}
        if "available" in msg_lower or "availability" in msg_lower:
            date = context.get("date", "2025-11-26")
            slots = self.av_tool.get_availability(date, "consultation")
            return {"type": "availability", "date": date, "slots": slots}
        if "confirm" in msg_lower or "yes" == msg_lower.strip():
            booking_info = context.get("booking")
            if not booking_info:
                return {"type": "error", "message": "No booking info provided."}
            booked = self.book_tool.book(booking_info)
            return {"type": "booking_confirmed", "details": booked}
        return {"type": "clarify", "message": "I didn't understand — could you tell me the reason for your visit or ask a question about the clinic?"}
