from pydantic import BaseModel
class ReportResponse(BaseModel):
    workflow_id: str
    status: str
    report: dict | None
