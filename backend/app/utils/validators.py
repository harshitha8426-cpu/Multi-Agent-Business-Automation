ALLOWED_TOOLS = {"validate_customer", "create_customer", "prepare_email", "send_email", "schedule_meeting"}

def validate_tool_name(name: str) -> str:
    if name not in ALLOWED_TOOLS:
        raise ValueError(f"Tool is not allowlisted: {name}")
    return name
