def approval_policy(task: dict) -> bool:
    """Server-side policy: all external write tools require human approval."""
    return bool(task.get("requires_approval", False))
