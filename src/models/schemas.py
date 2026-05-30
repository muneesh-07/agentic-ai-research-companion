from pydantic import BaseModel, Field
from typing import List, Optional
from uuid import UUID


# -----------------------------
# REQUEST MODEL
# -----------------------------
class ResearchRequest(BaseModel):
    topic: str = Field(
        ...,
        min_length=3,
        max_length=300,
        description="Research topic provided by the user"
    )


# -----------------------------
# RESPONSE MODEL
# -----------------------------
class ResearchResponse(BaseModel):
    session_id: UUID
    status: str
    message: str
    iteration: int
    quality_score: float = Field(
        ...,
        ge=0.0,
        le=10.0
    )


# -----------------------------
# SESSION MODEL
# -----------------------------
class SessionModel(BaseModel):
    session_id: UUID
    topic: str

    status: str

    research_output: str
    critique: str

    gaps: List[str]

    iteration: int = Field(
        ...,
        ge=1
    )

    quality_score: float = Field(
        ...,
        ge=0.0,
        le=10.0
    )

    created_at: Optional[str] = None