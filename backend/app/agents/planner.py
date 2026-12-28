from app.tools.tool_registry import TOOL_REGISTRY

def planner_agent(state: dict) -> dict:
    text = state["user_request"]
    tasks = [
        {"title": "Validate customer information", "tool": "validate_customer", "requires_approval": False},
        {"title": "Create customer record", "tool": "create_customer", "requires_approval": True},
        {"title": "Prepare welcome email", "tool": "prepare_email", "requires_approval": False},
        {"title": "Send welcome email", "tool": "send_email", "requires_approval": True},
    ]
    if "meeting" in text.lower() or "calendar" in text.lower():
        tasks.append({"title": "Schedule onboarding meeting", "tool": "schedule_meeting", "requires_approval": True})
    # The allowlist is enforced independently of model output.
    for task in tasks:
        if task["tool"] not in TOOL_REGISTRY:
            raise ValueError("Planner produced an unregistered tool")
    return {"plan": tasks, "status": "planned"}
