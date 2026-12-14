from app.prompts.entity_extraction import (build_entity_extraction_prompt,)
from app.services.llm_service import (generate_structured_entities,)
from app.schemas.entity_schema import EntityExtractionOutput


async def extract_news_entities(title: str,description: str,content: str,) -> EntityExtractionOutput:
    prompt = build_entity_extraction_prompt(
        title=title,
        description=description,
        content=content,
    )
    result = await generate_structured_entities(prompt)
    return result