from typing import Literal
from pydantic import BaseModel, Field

SentimentLabel = Literal["POSITIVE","NEGATIVE","NEUTRAL","MIXED","UNCERTAIN",]

class NewsSentimentOutput(BaseModel):
    sentiment: SentimentLabel = Field(
        description="Overall sentiment conveyed by the reported news."
    )
    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Model-estimated confidence in the sentiment classification."
    )
    reasoning: str = Field(
        description="Brief explanation of why this sentiment was selected."
    )
    key_factors: list[str] = Field(
        description="Important article details supporting the sentiment."
    )
    evidence: str = Field(
        description="Supporting text copied from the supplied article."
    )


class NewsSentimentRequest(BaseModel):
    title: str = Field(min_length=5, max_length=300)
    description: str = Field(min_length=10, max_length=2000)
    content: str = Field(min_length=50, max_length=15000)


class NewsSentimentResponse(BaseModel):
    success: bool
    analysis: NewsSentimentOutput