from typing import Any, TypedDict
from app.schemas.research_schema import (ResearchAnswerOutput,ResearchOptions,ResearchSource,ResearchImage,)

class ResearchState(TypedDict, total=False):
    """
    Shared state for the AI Research Assistant LangGraph workflow.

    Each graph node reads the state and returns only the
    fields it needs to update.
    """
    # User input
    question: str
    conversation_id: str | None
    research_options: ResearchOptions
    internal_sources_input: list[dict[str, Any]]

    #Query analysis
    analyzed_query: str
    search_queries: list[str]

    #Retrieved information
    internal_sources: list[ResearchSource]
    web_sources: list[ResearchSource]
    sources: list[ResearchSource]
    images: list[ResearchImage]

    #Evidence evaluation
    evidence_sufficient: bool
    evidence_feedback: str
    missing_aspects: list[str]

    #Answer generation
    answer_output: ResearchAnswerOutput | None
    citations: list[dict[str, Any]]
    citation_verification_passed: bool
    citation_verification_errors: list[str]
    follow_up_questions: list[str]

    #Workflow control
    retry_count: int
    errors: list[str]

    #Final metadata
    research_mode: str
