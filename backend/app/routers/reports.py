from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Workflow, User
from app.core.security import get_current_user
from app.core.permissions import ensure_workflow_owner

router = APIRouter(prefix="/api/v1/reports", tags=["Reports"])

@router.get("/{workflow_id}")
def get_report(workflow_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    w = ensure_workflow_owner(db.get(Workflow, workflow_id), user)
    return {"workflow_id": w.id, "status": w.status, "report": w.report}
