from app.prompts.news_classification import (build_news_classification_prompt,)
from app.services.llm_service import (generate_structured_classification,)
from app.schemas.classification_schema import NewsClassificationOutput


async def classify_news_article(title: str,description: str,content: str,) -> NewsClassificationOutput:
    prompt = build_news_classification_prompt(
        title=title,
        description=description,
        content=content,
    )
    result = await generate_structured_classification(prompt)
    return result