from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models import Approval

def pending_for_workflow(db: Session, workflow_id: str):
    return db.scalars(select(Approval).where(Approval.workflow_id == workflow_id, Approval.status == "pending")).all()
