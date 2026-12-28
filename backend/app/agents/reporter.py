def reporter_agent(state: dict) -> dict:
    checks = state.get("verification", [])
    return {"report": {
        "total_tasks": len(checks),
        "verified_tasks": sum(1 for c in checks if c["passed"]),
        "pending_approval_tasks": sum(1 for c in checks if c["status"] == "awaiting_approval"),
        "status": "awaiting_approval" if any(c["status"] == "awaiting_approval" for c in checks) else "completed"
    }}
