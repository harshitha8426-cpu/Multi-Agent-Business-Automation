from sqlalchemy.orm import Session
from app.models import Workflow, Task, Approval
from app.agents.graph import build_graph
from app.services.logging_service import write_log

def plan_workflow(db: Session, workflow: Workflow):
    result = build_graph().invoke({"workflow_id": workflow.id, "user_request": workflow.description})
    workflow.plan = result["plan"]
    workflow.report = result.get("report")
    for item in workflow.plan:
        task = Task(workflow_id=workflow.id, title=item["title"], tool_name=item["tool"], status="awaiting_approval" if item["requires_approval"] else "completed", requires_approval=item["requires_approval"])
        db.add(task)
        db.flush()
        write_log(db, workflow.id, "planner", item["tool"], task.status, item["title"], task.id)
        if item["requires_approval"]:
            db.add(Approval(workflow_id=workflow.id, task_id=task.id, action_payload={"tool": item["tool"], "title": item["title"]}))
    workflow.status = "awaiting_approval" if any(x["requires_approval"] for x in workflow.plan) else "completed"
    db.commit()
    return result
