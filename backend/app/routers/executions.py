from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.database import get_db
from app.models import Workflow, ExecutionLog, User
from app.core.security import get_current_user
from app.core.permissions import ensure_workflow_owner

router = APIRouter(prefix="/api/v1/executions", tags=["Executions"])

@router.get("/{workflow_id}/logs")
def logs(workflow_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    ensure_workflow_owner(db.get(Workflow, workflow_id), user)
    rows = db.scalars(select(ExecutionLog).where(ExecutionLog.workflow_id == workflow_id).order_by(ExecutionLog.created_at)).all()
    return [{"id": x.id, "agent": x.agent_name, "action": x.action, "status": x.status, "message": x.message, "created_at": x.created_at} for x in rows]
