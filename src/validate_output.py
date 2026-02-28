from pydantic import BaseModel

class ValidationOutput(BaseModel):
    completed: bool
    summary: str | None = None
    followup_question: str | None = None