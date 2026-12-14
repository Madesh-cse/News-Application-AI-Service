from app.prompts.multilingual_news import (build_multilingual_news_prompt,)
from app.services.llm_service import (generate_multilingual_news,)
from app.schemas.multilingual_schema import MultilingualNewsOutput


async def process_multilingual_news(title: str,description: str,content: str,source_language: str,target_language: str,) -> MultilingualNewsOutput:
    prompt = build_multilingual_news_prompt(
        title=title,
        description=description,
        content=content,
        source_language=source_language,
        target_language=target_language,
    )
    result = await generate_multilingual_news(prompt)
    return result