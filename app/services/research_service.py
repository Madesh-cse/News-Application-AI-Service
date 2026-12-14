import uuid
from app.graphs.research_graph import research_graph
from app.providers.base import ProviderError
from app.schemas.research_schema import (ResearchRequest,ResearchResponse,ResearchResult,ResearchMetadata,ResearchMode,SourceType,)

class ResearchService:
    def __init__(self, graph=research_graph):
        self.graph = graph

    async def conduct_research(self, request: ResearchRequest,) -> ResearchResponse:
        """
        Coordinate the LangGraph research workflow and
        convert its output into the API response.
        """
        #Prepare the initial graph state.
        initial_state = {
            "question": request.question,
            "conversation_id": request.conversation_id,
            "research_options": request.research_options,
            "internal_sources_input": [
                article.model_dump(mode="python")
                for article in request.internal_sources
            ],
            "retry_count": 0,
            "errors": [],
        }

        # Execute the complete LangGraph workflow.
        try:
            graph_result = await self.graph.ainvoke(initial_state)
        except ProviderError:
            raise
        except Exception as exc:
            raise ProviderError(
                f"Research workflow failed: {exc}"
            ) from exc

        # Retrieve the generated answer.
        answer_output = graph_result.get("answer_output")
        if answer_output is None:
            raise ProviderError("Research workflow did not generate an answer.")
        #Check citation verification results.
        verification_passed = graph_result.get("citation_verification_passed",False,)
        verification_errors = graph_result.get("citation_verification_errors",[],)
        if not verification_passed:
            raise ProviderError(
                "Citation verification failed: "
                + "; ".join(verification_errors)
            )

        #Retrieve normalized research data.
        sources = graph_result.get("sources", [])
        images = graph_result.get("images", [])
        if not sources:
            raise ProviderError("No research sources were retrieved.")

        #Calculate source counts.
        internal_count = sum(
            source.source_type == SourceType.INTERNAL_ARTICLE
            for source in sources
        )
        web_count = sum(
            source.source_type == SourceType.WEB
            for source in sources
        )
        # Determine research mode.
        if internal_count and web_count:
            research_mode = ResearchMode.HYBRID
        elif internal_count:
            research_mode = ResearchMode.INTERNAL
        else:
            research_mode = ResearchMode.WEB

        #Construct the final research result.
        result = ResearchResult(
            research_id=f"research_{uuid.uuid4().hex[:12]}",
            conversation_id=request.conversation_id,
            question=request.question,
            answer=answer_output.answer,
            sources=sources,
            images=images,
            citations=answer_output.citations,
            follow_up_questions=answer_output.follow_up_questions,
            research_metadata=ResearchMetadata(
                retrieved_internal_sources=internal_count,
                retrieved_web_sources=web_count,
                research_mode=research_mode,
            ),
        )
        return ResearchResponse(
            success=True,
            data=result,
        )

research_service = ResearchService()
