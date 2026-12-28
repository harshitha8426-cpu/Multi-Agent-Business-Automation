def verifier_agent(state: dict) -> dict:
    checks = []
    for item in state.get("results", []):
        passed = item["status"] in {"completed", "awaiting_approval"}
        checks.append({"task": item["task"]["title"], "passed": passed, "status": item["status"]})
    return {"verification": checks, "status": "verified"}
