from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models import Workflow

def list_user_workflows(db: Session, user_id: str):
    return db.scalars(select(Workflow).where(Workflow.user_id == user_id).order_by(Workflow.created_at.desc())).all()
