from typing import Literal
from pydantic import BaseModel, Field

Language = Literal["en", "ta"]


class MultilingualNewsOutput(BaseModel):
    translated_title: str = Field(description="Article title translated into the target language.")
    translated_description: str = Field(description="Article description translated into the target language.")
    translated_content: str = Field(description="Full article content translated into the target language.")
    explanation: str = Field(description="A clear news explanation in the target language.")
    short_summary: str = Field(description="A concise summary in the target language.")
    medium_summary: str = Field(description="A medium-length summary in the target language.")
    detailed_summary: str = Field( description="A detailed summary in the target language.")
    key_takeaways: list[str] = Field(
        min_length=1,
        max_length=7,
        description="Important facts in the target language."
    )


class MultilingualNewsRequest(BaseModel):
    title: str = Field(min_length=5, max_length=300)
    description: str = Field(min_length=10, max_length=2000)
    content: str = Field(min_length=50, max_length=15000)
    source_language: Language
    target_language: Language


class MultilingualNewsResponse(BaseModel):
    success: bool
    source_language: Language
    target_language: Language
    result: MultilingualNewsOutput