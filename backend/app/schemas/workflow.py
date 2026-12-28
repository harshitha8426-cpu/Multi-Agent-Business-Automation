from pydantic import BaseModel, Field
class WorkflowCreate(BaseModel):
    title: str = Field(min_length=2, max_length=255)
    description: str = Field(min_length=5, max_length=10000)
class WorkflowResponse(BaseModel):
    id: str
    title: str
    status: str
