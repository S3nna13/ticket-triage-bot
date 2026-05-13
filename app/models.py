"""Pydantic models."""
from typing import Optional

from pydantic import BaseModel, Field


class TicketInput(BaseModel):
    subject: str = Field(..., min_length=1)
    body: str = Field(..., min_length=1)
    user_name: Optional[str] = None
    user_department: Optional[str] = None
    user_vip: Optional[bool] = False


class ClassificationResult(BaseModel):
    category: str
    subcategory: str
    priority: str
    confidence: float
    reasoning: str
    suggested_assignee_group: str
    estimated_resolution_hours: int


class TicketResponse(BaseModel):
    greeting: str
    acknowledgment: str
    initial_steps: list[str]
    escalation_note: str
    expected_timeline: str
    closing: str
    full_text: str


class TriageResult(BaseModel):
    classification: ClassificationResult
    suggested_response: TicketResponse
    processing_time_ms: float
    request_id: str
