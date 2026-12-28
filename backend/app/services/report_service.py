def build_report(plan: list, results: list) -> dict:
    return {"planned_tasks": len(plan), "executed_non_write_tasks": len(results), "note": "External write actions remain mocked and approval-gated."}
