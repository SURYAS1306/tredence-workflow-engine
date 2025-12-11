from pydantic import BaseModel

class WorkflowState(BaseModel):
    text: str | None = None
    functions: int | None = None
    issues: int | None = None
    quality_score: int = 0
