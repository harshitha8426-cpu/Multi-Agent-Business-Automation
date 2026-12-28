def prepare_email(payload: dict) -> dict:
    return {"success": True, "draft": payload}

def send_email(payload: dict) -> dict:
    # Mock only: this function does not send email.
    return {"success": True, "mode": "mock", "message": "Email send simulated", "payload": payload}
