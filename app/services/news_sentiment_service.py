from app.prompts.news_sentiment import (build_news_sentiment_prompt,)
from app.services.llm_service import (generate_structured_sentiment,)
from app.schemas.sentiment_schema import NewsSentimentOutput

async def analyze_news_sentiment(title: str,description: str,content: str,) -> NewsSentimentOutput:
    prompt = build_news_sentiment_prompt(
        title=title,
        description=description,
        content=content,
    )
    result = await generate_structured_sentiment(prompt)
    return result