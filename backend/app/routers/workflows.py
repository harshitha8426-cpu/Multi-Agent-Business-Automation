from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.database import get_db
from app.models import Workflow, User, Task
from app.schemas.workflow import WorkflowCreate
from app.core.security import get_current_user
from app.core.permissions import ensure_workflow_owner
from app.workers.workflow_worker import run_workflow

router = APIRouter(prefix="/api/v1/workflows", tags=["Workflows"])

@router.post("/")
def create(body: WorkflowCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    item = Workflow(user_id=user.id, title=body.title, description=body.description)
    db.add(item); db.commit(); db.refresh(item)
    return {"id": item.id, "title": item.title, "status": item.status}

@router.get("/")
def list_all(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    rows = db.scalars(select(Workflow).where(Workflow.user_id == user.id).order_by(Workflow.created_at.desc())).all()
    return [{"id": w.id, "title": w.title, "status": w.status, "created_at": w.created_at} for w in rows]

@router.get("/{workflow_id}")
def detail(workflow_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    w = ensure_workflow_owner(db.get(Workflow, workflow_id), user)
    tasks = db.scalars(select(Task).where(Task.workflow_id == w.id)).all()
    return {"id": w.id, "title": w.title, "description": w.description, "status": w.status, "plan": w.plan, "report": w.report,
            "tasks": [{"id": t.id, "title": t.title, "status": t.status, "tool": t.tool_name} for t in tasks]}

@router.post("/{workflow_id}/run")
def run(workflow_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    w = ensure_workflow_owner(db.get(Workflow, workflow_id), user)
    if w.status not in {"pending", "failed"}:
        raise HTTPException(409, "Workflow is not in a runnable state")
    w.status = "queued"; db.commit()
    run_workflow.delay(w.id)
    return {"workflow_id": w.id, "status": "queued"}
