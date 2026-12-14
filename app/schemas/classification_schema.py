from typing import Literal
from pydantic import BaseModel, Field

NewsCategory = Literal["Politics","Technology","Business","Sports","Entertainment","Science","Health","World","India",]

class NewsClassificationOutput(BaseModel):

    primary_category: NewsCategory = Field(
        description="The single most relevant category for the article."
    )

    secondary_categories: list[NewsCategory] = Field(
        description="Other relevant categories, excluding the primary category."
    )

    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Model's estimated confidence in the primary classification."
    )

    reasoning: str = Field(
        description="A brief explanation based on the article's subject."
    )

    evidence: str = Field(
        description="A supporting phrase from the supplied article."
    )


class NewsClassificationRequest(BaseModel):
    title: str = Field(min_length=5, max_length=300)
    description: str = Field(min_length=10, max_length=2000)
    content: str = Field(min_length=50, max_length=15000)


class NewsClassificationResponse(BaseModel):
    success: bool
    classification: NewsClassificationOutput