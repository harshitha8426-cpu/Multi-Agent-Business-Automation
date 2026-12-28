from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.database import get_db
from app.models import Approval, Workflow, Task, User
from app.schemas.approval import ApprovalDecision
from app.core.security import get_current_user
from app.core.permissions import ensure_workflow_owner
from app.services.logging_service import write_log

router = APIRouter(prefix="/api/v1/approvals", tags=["Approvals"])

@router.get("/")
def list_pending(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    rows = db.scalars(select(Approval).join(Workflow, Workflow.id == Approval.workflow_id).where(Workflow.user_id == user.id, Approval.status == "pending")).all()
    return [{"id": a.id, "workflow_id": a.workflow_id, "task_id": a.task_id, "payload": a.action_payload, "status": a.status} for a in rows]

@router.post("/{approval_id}/decision")
def decide(approval_id: str, body: ApprovalDecision, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    a = db.get(Approval, approval_id)
    if a is None:
        raise HTTPException(404, "Approval not found")
    w = ensure_workflow_owner(db.get(Workflow, a.workflow_id), user)
    if a.status != "pending":
        raise HTTPException(409, "Approval already reviewed")
    a.status = "approved" if body.approved else "rejected"
    a.reviewed_by = user.id
    task = db.get(Task, a.task_id)
    task.status = a.status
    if not body.approved:
        w.status = "rejected"
    else:
        remaining = db.scalar(select(Approval).where(Approval.workflow_id == w.id, Approval.status == "pending", Approval.id != a.id))
        if remaining is None:
            w.status = "approved_pending_execution"
    write_log(db, w.id, "approval", "decision", a.status, f"Reviewed by {user.email}", task.id)
    db.commit()
    return {"approval_id": a.id, "status": a.status, "workflow_status": w.status}
