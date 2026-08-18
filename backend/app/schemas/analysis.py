from pydantic import BaseModel, Field

class AnalyzeRequest(BaseModel):
    resume_id: int
    job_description: str = Field(min_length=30)
