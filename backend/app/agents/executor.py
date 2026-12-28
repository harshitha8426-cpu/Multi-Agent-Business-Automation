from app.tools.tool_registry import TOOL_REGISTRY

def executor_agent(state: dict) -> dict:
    results = []
    for task in state.get("plan", []):
        tool = TOOL_REGISTRY[task["tool"]]
        if task["requires_approval"]:
            results.append({"task": task, "status": "awaiting_approval"})
        else:
            results.append({"task": task, "status": "completed", "output": tool.execute({})})
    return {"results": results, "status": "executed"}
