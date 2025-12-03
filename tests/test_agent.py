from backend.agent.scheduling_agent import SchedulingAgent

def test_faq():
    agent = SchedulingAgent()
    resp = agent.handle_message("What insurance do you accept?", {})
    assert resp["type"] == "faq"
    assert "Insurance accepted" in resp["answer"]

def test_booking_flow():
    agent = SchedulingAgent()
    r1 = agent.handle_message("I want to book an appointment", {})
    assert r1["type"] == "ask"
    r2 = agent.handle_message("What is available?", {"date":"2025-11-26"})
    assert r2["type"] == "availability"
