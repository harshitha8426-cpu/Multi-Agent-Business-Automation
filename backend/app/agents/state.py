from typing import TypedDict, Any
class WorkflowState(TypedDict, total=False):
    workflow_id: str
    user_request: str
    plan: list[dict[str, Any]]
    results: list[dict[str, Any]]
    verification: list[dict[str, Any]]
    report: dict[str, Any]
    status: str
    error: str | None
