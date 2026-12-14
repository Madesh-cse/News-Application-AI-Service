from app.prompts.news_explainer import (ExplanationLevel,build_news_explanation_prompt,)
from app.services.llm_service import generate_structured_explanation
from app.schemas.llm_schema import NewsExplanationOutput


async def explain_news_article(title: str,description: str,content: str,level: ExplanationLevel,) -> NewsExplanationOutput:
    prompt = build_news_explanation_prompt(
        title=title,
        description=description,
        content=content,
        level=level,
    )
    result = await generate_structured_explanation(prompt)
    return result
