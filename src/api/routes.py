from fastapi import APIRouter
from uuid import uuid4

from src.models.schemas import (
    ResearchRequest,
    ResearchResponse,
    SessionModel
)

router = APIRouter()


@router.post("/research", response_model=ResearchResponse)
def start_research(request: ResearchRequest):

    return ResearchResponse(
        session_id=uuid4(),
        status="started",
        message=f"Research started for {request.topic}",
        iteration=1,
        quality_score=0.0
    )