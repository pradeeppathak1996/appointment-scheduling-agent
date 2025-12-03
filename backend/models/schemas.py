from pydantic import BaseModel, EmailStr
from typing import Optional, List

class Patient(BaseModel):
    name: str
    email: EmailStr
    phone: str
    reason: Optional[str] = None

class BookingRequest(BaseModel):
    appointment_type: str
    date: str
    start_time: str
    patient: Patient

class AvailabilityQuery(BaseModel):
    date: str
    appointment_type: str
