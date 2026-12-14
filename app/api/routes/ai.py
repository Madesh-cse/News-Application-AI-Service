
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from openai import APIError, APITimeoutError, AuthenticationError
from app.services.news_explainer_service import explain_news_article
from app.schemas.explain_schema import (ExplanationLevel, NewsExplainRequest,NewsExplainResponse,)
import logging
from app.core.exceptions import AIOutputError
from app.schemas.entity_schema import (EntityExtractionRequest,EntityExtractionResponse,)
from app.services.entity_extraction_service import (extract_news_entities,)
from app.schemas.classification_schema import (NewsClassificationRequest, NewsClassificationResponse,)
from app.services.news_classification_service import (classify_news_article,)
from app.schemas.sentiment_schema import (NewsSentimentRequest,NewsSentimentResponse,)
from app.services.news_sentiment_service import ( analyze_news_sentiment,)
from app.schemas.multilingual_schema import (MultilingualNewsRequest, MultilingualNewsResponse,)
from app.services.multilingual_news_service import (process_multilingual_news,)


router = APIRouter()
logger = logging.getLogger(__name__)


class AIRequest(BaseModel):
    prompt: str = Field(min_length=3, max_length=2000)


class AIResponse(BaseModel):
    success: bool
    model: str
    response: str



@router.post("/explain",response_model=NewsExplainResponse,)
async def explain_news(request: NewsExplainRequest):
    try:
        result = await explain_news_article(
            title=request.title,
            description=request.description,
            content=request.content,
            level=request.level,
        )
        return NewsExplainResponse(
          success=True,
          level=request.level,
          headline=result.headline,
          explanation=result.explanation,
          summaries=result.summaries.model_dump(),
          key_takeaways=result.key_takeaways,
          important_terms=[
              term.model_dump()
              for term in result.important_terms
            ],
            limitations=result.limitations,
        )
    except AuthenticationError:
        logger.exception("AI provider authentication failed")
        raise HTTPException(
            status_code=503,
            detail="AI provider authentication failed.",
        )
    except APITimeoutError:
        logger.exception("AI provider request timed out")
        raise HTTPException(
            status_code=504,
            detail="AI provider request timed out.",
        )
    except AIOutputError:
        logger.exception("AI provider returned invalid output")
        raise HTTPException(
            status_code=502,
            detail="AI service could not generate a valid explanation.",
    )
    except APIError:
        logger.exception("AI provider API request failed")
        raise HTTPException(
            status_code=502,
            detail="AI provider request failed.",
        )

    except Exception:
        logger.exception("Unexpected error in news explanation endpoint")
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred.",
    )
        

@router.post("/entities",response_model=EntityExtractionResponse,)
async def extract_entities(request: EntityExtractionRequest):
    try:
        result = await extract_news_entities(
            title=request.title,
            description=request.description,
            content=request.content,
        )

        return EntityExtractionResponse(
            success=True,
            count=len(result.entities),
            entities=result.entities,
        )

    except AuthenticationError:
        logger.exception("AI provider authentication failed")
        raise HTTPException(
            status_code=503,
            detail="AI service authentication failed.",
        )

    except APITimeoutError:
        logger.exception("AI entity extraction timed out")
        raise HTTPException(
            status_code=504,
            detail="AI service timed out. Please try again.",
        )

    except AIOutputError:
        logger.exception("AI provider returned invalid entity output")
        raise HTTPException(
            status_code=502,
            detail="AI service could not extract valid entities.",
        )

    except APIError:
        logger.exception("AI provider API request failed")
        raise HTTPException(
            status_code=502,
            detail="AI provider request failed. Please try again.",
        )

    except Exception:
        logger.exception("Unexpected error in entity extraction endpoint")
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred.",
        )


@router.post("/classify",response_model=NewsClassificationResponse,)
async def classify_news(request: NewsClassificationRequest):
    try:
        result = await classify_news_article(
            title=request.title,
            description=request.description,
            content=request.content,
        )
        return NewsClassificationResponse(
            success=True,
            classification=result,
        )

    except AuthenticationError:
        logger.exception("AI provider authentication failed")
        raise HTTPException(
            status_code=503,
            detail="AI service authentication failed.",
        )

    except APITimeoutError:
        logger.exception("AI classification request timed out")
        raise HTTPException(
            status_code=504,
            detail="AI service timed out. Please try again.",
        )

    except AIOutputError:
        logger.exception("AI provider returned invalid classification output")
        raise HTTPException(
            status_code=502,
            detail="AI service could not classify the article.",
        )

    except APIError:
        logger.exception("AI provider API request failed")
        raise HTTPException(
            status_code=502,
            detail="AI provider request failed. Please try again.",
        )

    except Exception:
        logger.exception("Unexpected error in news classification endpoint")
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred.",
        )
        


@router.post("/sentiment",response_model=NewsSentimentResponse,)
async def analyze_sentiment(request: NewsSentimentRequest):
    try:
        result = await analyze_news_sentiment(
            title=request.title,
            description=request.description,
            content=request.content,
        )

        return NewsSentimentResponse(
            success=True,
            analysis=result,
        )

    except AuthenticationError:
        logger.exception("AI provider authentication failed")
        raise HTTPException(
            status_code=503,
            detail="AI service authentication failed.",
        )

    except APITimeoutError:
        logger.exception("AI sentiment analysis timed out")
        raise HTTPException(
            status_code=504,
            detail="AI service timed out. Please try again.",
        )

    except AIOutputError:
        logger.exception("AI provider returned invalid sentiment output")
        raise HTTPException(
            status_code=502,
            detail="AI service could not analyze sentiment.",
        )

    except APIError:
        logger.exception("AI provider API request failed")
        raise HTTPException(
            status_code=502,
            detail="AI provider request failed. Please try again.",
        )

    except Exception:
        logger.exception("Unexpected error in sentiment analysis endpoint")
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred.",
        )
        
        
@router.post("/multilingual",response_model=MultilingualNewsResponse,)
async def multilingual_news(request: MultilingualNewsRequest):
    try:
        result = await process_multilingual_news(
            title=request.title,
            description=request.description,
            content=request.content,
            source_language=request.source_language,
            target_language=request.target_language,
        )

        return MultilingualNewsResponse(
            success=True,
            source_language=request.source_language,
            target_language=request.target_language,
            result=result,
        )

    except AuthenticationError:
        logger.exception("AI provider authentication failed")
        raise HTTPException(
            status_code=503,
            detail="AI service authentication failed.",
        )

    except APITimeoutError:
        logger.exception("Multilingual AI request timed out")
        raise HTTPException(
            status_code=504,
            detail="AI service timed out. Please try again.",
        )

    except AIOutputError:
        logger.exception("AI provider returned invalid multilingual output")
        raise HTTPException(
            status_code=502,
            detail="AI service could not generate valid multilingual output.",
        )

    except APIError:
        logger.exception("AI provider API request failed")
        raise HTTPException(
            status_code=502,
            detail="AI provider request failed. Please try again.",
        )

    except Exception:
        logger.exception("Unexpected error in multilingual news endpoint")
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred.",
        )