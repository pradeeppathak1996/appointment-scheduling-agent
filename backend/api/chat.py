from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from backend.agent.scheduling_agent import SchedulingAgent

router = APIRouter()
agent = SchedulingAgent()

class UserMessage(BaseModel):
    user_id: Optional[str] = "anonymous"
    message: str
    context: Optional[dict] = None

@router.post("/message")
def message(msg: UserMessage):
    """
    Send user message to the agent and get a response.
    """
    resp = agent.handle_message(msg.message, msg.context or {})
    return resp
