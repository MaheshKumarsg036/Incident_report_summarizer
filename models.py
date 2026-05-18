from pydantic import BaseModel, Field
from typing import List

class IncidentSummary(BaseModel):
    summary: str = Field(..., description="A crisp executive summary of the incident")
    root_cause: str = Field(..., description="The identified root cause of the incident")
    severity: str = Field(..., description="The severity level (e.g., Low, Medium, High, Critical)")
    impact: str = Field(..., description="Brief description of the impact on users or systems")
    actions: List[str] = Field(..., description="List of next steps or action items")
    thought_process: str = Field(..., description="The internal chain-of-thought reasoning")

class IncidentRequest(BaseModel):
    raw_text: str
