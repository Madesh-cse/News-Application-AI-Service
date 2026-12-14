import logging
from fastapi import APIRouter, HTTPException, status
from app.schemas.research_schema import ResearchRequest, ResearchResponse
from app.services.research_service import research_service
from app.providers.base import ProviderError


logger = logging.getLogger(__name__)
router = APIRouter(
    prefix="/research",
    tags=["AI Research Assistant"],
)

@router.post("/answer",response_model=ResearchResponse,status_code=status.HTTP_200_OK,)
async def answer_research_question(request: ResearchRequest,) -> ResearchResponse:
    try:
        result = await research_service.conduct_research(request)
        return result
    except ProviderError as exc:
        logger.exception("Research provider error")
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(exc),
        ) from exc
    except Exception as exc:
        logger.exception("Unexpected error during AI research")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred during research.",
        ) from exc
