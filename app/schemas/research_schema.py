from enum import Enum
from typing import Any
from datetime import datetime, timezone
from pydantic import (BaseModel,ConfigDict,Field,field_validator, model_validator)

class SourceType(str, Enum):
    INTERNAL_ARTICLE = "internal_article"
    WEB = "web"
    
class ResearchMode(str, Enum):
    INTERNAL = "internal"
    WEB = "web"
    HYBRID = "hybrid"

class TimeRange(str, Enum):
    DAY = "day"
    WEEK = "week"
    MONTH = "month"
    YEAR = "year"
    ANY = "any"
    
class ResearchOptions(BaseModel):
    model_config = ConfigDict(extra="forbid")
    include_internal: bool = True
    include_web: bool = True
    max_internal_sources: int = Field(default=5, ge=1, le=10)
    max_web_sources: int = Field(default=5, ge=1, le=10)
    time_range: TimeRange = TimeRange.ANY
    @model_validator(mode="after")
    def validate_source_selection(self):
        if not self.include_internal and not self.include_web:
            raise ValueError("At least one research source must be enabled.")
        return self
    

# Internal article sources
class InternalArticleInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    article_id: str = Field(min_length=24, max_length=24)
    title: str = Field(min_length=5, max_length=300)
    content: str = Field(min_length=50)
    slug: str = Field(min_length=1, max_length=300)
    published_at: datetime | None = None
    @field_validator("article_id")
    @classmethod
    def validate_article_id(cls, value: str)-> str:
        if not all(char in "0123456789abcdefABCDEF" for char in value):
            raise ValueError("article_id must be a valid MongoDB ObjectId.")
        return value
    @field_validator("title", "content", "slug")
    @classmethod
    def validate_non_empty_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("This field cannot be empty.")
        return value
    
# Normalized research source and Both connectors must eventually produce this same structure.
class ResearchSource(BaseModel):
    model_config = ConfigDict(extra="forbid")
    source_id: str = Field(min_length=1)
    source_type: SourceType
    title: str = Field(min_length=1, max_length=500)
    content: str = Field(min_length=1)
    url: str = Field(min_length=1)
    published_at: datetime | None = None
    retrieved_at: datetime = Field( default_factory=lambda: datetime.now(timezone.utc))
    domain: str | None = None
    relevance_score: float | None = Field(default=None, ge=0.0,le=1.0,)
    metadata: dict[str, Any] = Field(default_factory=dict)
    
# Research image
class ResearchImage(BaseModel):
    model_config = ConfigDict(extra="forbid")
    url: str = Field(min_length=1)
    description: str = Field(default="", max_length=1000)
    @field_validator("url")
    @classmethod
    def validate_image_url(cls, value: str) -> str:
        value = value.strip()
        if not value.startswith(("https://", "http://")):
            raise ValueError("Image URL must use HTTP or HTTPS.")
        return value


# Citation model
class ResearchCitation(BaseModel):
    model_config = ConfigDict(extra="forbid")
    citation_id: int = Field(ge=1)
    source_id: str = Field(min_length=1)
    claim: str = Field(min_length=1)
    evidence: str = Field(min_length=1)


# LLM research answer
class ResearchAnswerOutput(BaseModel):
   model_config = ConfigDict(extra="forbid")
   answer: str = Field(min_length=1)
   citations: list[ResearchCitation] = Field(default_factory=list,max_length=30,)
   follow_up_questions: list[str] = Field( default_factory=list, max_length=5,)
   
#  FastAPI research request for validate a input

class ResearchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    question: str = Field(min_length=5, max_length=2000)
    conversation_id: str | None = None
    research_options: ResearchOptions = Field(default_factory=ResearchOptions)
    internal_sources: list[InternalArticleInput] = Field(default_factory=list, max_length=10)

    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str) -> str:
        value = value.strip()
        if len(value) < 5:
            raise ValueError("Research question must contain at least 5 characters.")
        return value

    @model_validator(mode="after")
    def validate_internal_sources(self):
        if (
            self.research_options.include_internal
            and not self.internal_sources
            and not self.research_options.include_web
        ):
            raise ValueError("No sources available for research.")

        if not self.research_options.include_internal and self.internal_sources:
            raise ValueError(
                "Internal sources were supplied while internal research is disabled."
            )

        if len(self.internal_sources) > self.research_options.max_internal_sources:
            raise ValueError("Too many internal sources supplied.")

        return self
    

#  Research metadata
class ResearchMetadata(BaseModel):
    model_config = ConfigDict(extra="forbid")
    retrieved_internal_sources: int = Field(default=0, ge=0)
    retrieved_web_sources: int = Field(default=0, ge=0)
    research_mode: ResearchMode

# Research result
class ResearchResult(BaseModel):
    model_config = ConfigDict(extra="forbid")
    research_id: str
    conversation_id: str | None = None
    question: str
    answer: str
    sources: list[ResearchSource] = Field(default_factory=list)
    images: list[ResearchImage] = Field(default_factory=list)
    citations: list[ResearchCitation] = Field(default_factory=list)
    follow_up_questions: list[str] = Field(default_factory=list)
    research_metadata: ResearchMetadata

# API response model for research
class ResearchResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")
    success: bool = True
    data: ResearchResult
    

# ResearchRequest

# Question + options + internal articles


# Source connectors

# Internal articles + external web pages


# ResearchSource

# Unified evidence structure


# ResearchAnswerOutput

# LLM answer + citation references


# ResearchResponse

# Validated citations + source metadata + answer