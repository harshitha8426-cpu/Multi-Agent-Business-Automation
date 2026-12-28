from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from app.database import get_db
from app.models import Workflow, Approval, User
from app.core.security import get_current_user

router = APIRouter(prefix="/api/v1/dashboard", tags=["Dashboard"])

@router.get("/stats")
def stats(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    workflows = db.scalars(select(Workflow).where(Workflow.user_id == user.id)).all()
    approvals = db.scalar(select(func.count(Approval.id)).join(Workflow).where(Workflow.user_id == user.id, Approval.status == "pending")) or 0
    return {"total": len(workflows), "completed": sum(w.status == "completed" for w in workflows),
            "active": sum(w.status in {"queued", "planning", "running"} for w in workflows), "pending_approvals": approvals}
