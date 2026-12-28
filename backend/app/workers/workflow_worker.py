from app.workers.celery_app import celery_app
from app.database import SessionLocal
from app.models import Workflow
from app.services.execution_service import plan_workflow

@celery_app.task(name="workflow.run")
def run_workflow(workflow_id: str):
    db = SessionLocal()
    try:
        workflow = db.get(Workflow, workflow_id)
        if workflow is None:
            return {"status": "not_found"}
        workflow.status = "planning"
        db.commit()
        plan_workflow(db, workflow)
        return {"status": workflow.status, "workflow_id": workflow_id}
    except Exception:
        db.rollback()
        workflow = db.get(Workflow, workflow_id)
        if workflow:
            workflow.status = "failed"
            db.commit()
        raise
    finally:
        db.close()
