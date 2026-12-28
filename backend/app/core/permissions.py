from fastapi import HTTPException
from app.models import Workflow, User

def ensure_workflow_owner(workflow: Workflow | None, user: User) -> Workflow:
    if workflow is None or workflow.user_id != user.id:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return workflow
