from typing import Literal
from pydantic import BaseModel, Field


ExplanationLevel = Literal[
    "beginner",
    "intermediate",
    "expert",
]


class NewsExplainRequest(BaseModel):
    title: str = Field(min_length=5, max_length=300)
    description: str = Field(min_length=10, max_length=2000)
    content: str = Field(min_length=50, max_length=15000)
    level: ExplanationLevel
    
class ImportantTerm(BaseModel):
    term: str
    meaning: str

class ArticleSummaries(BaseModel):
    short: str
    medium: str
    detailed: str

class NewsExplainResponse(BaseModel):
    success: bool
    level: ExplanationLevel
    headline: str
    explanation: str
    summaries: ArticleSummaries
    key_takeaways: list[str] = Field(
        min_length=3,
        max_length=10,
    )
    important_terms: list[ImportantTerm]
    limitations: list[str]