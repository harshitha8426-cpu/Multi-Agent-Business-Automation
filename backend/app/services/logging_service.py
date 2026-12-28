from sqlalchemy.orm import Session
from app.models import ExecutionLog

def write_log(db: Session, workflow_id: str, agent: str, action: str, status: str, message: str = "", task_id: str | None = None):
    db.add(ExecutionLog(workflow_id=workflow_id, task_id=task_id, agent_name=agent, action=action, status=status, message=message))
