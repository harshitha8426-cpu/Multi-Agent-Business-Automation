def validate_customer(payload: dict) -> dict:
    required = ("name", "email")
    missing = [key for key in required if not payload.get(key)]
    return {"success": not missing, "missing_fields": missing, "customer": payload}

def create_customer(payload: dict) -> dict:
    # Mock only: replace with a CRM API adapter after OAuth and approval controls are implemented.
    return {"success": True, "mode": "mock", "record": payload}
