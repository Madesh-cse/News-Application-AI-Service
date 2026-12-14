from fastapi import APIRouter, HTTPException
from app.providers.base import ProviderError
from app.schemas.topic_match_schema import (TopicMatchRequest,TopicMatchResponse,)
from app.services.topic_match_service import topic_match_service


router = APIRouter()


@router.post("/topic-match",response_model=TopicMatchResponse,)
async def match_article_topics(request: TopicMatchRequest,):
    try:
        result = await topic_match_service.match_article_to_topics(request)
        return result
    except ProviderError as exc:
        raise HTTPException(
            status_code=502,
            detail=str(exc),
        ) from exc
