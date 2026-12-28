def schedule_meeting(payload: dict) -> dict:
    # Mock only: no calendar event is created.
    return {"success": True, "mode": "mock", "event": payload}
