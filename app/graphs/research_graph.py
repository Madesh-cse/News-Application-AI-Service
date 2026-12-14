from langgraph.graph import StateGraph, START, END
from app.graphs.research_state import ResearchState
from app.graphs.research_nodes import (analyze_research_query,retrieve_internal_sources,retrieve_web_sources,evaluate_research_evidence, refine_research_queries, retry_web_research, generate_research_answer,verify_research_citations)

async def merge_retrieval_results(state: ResearchState)-> dict:
    internal_sources = state.get("internal_sources", [])
    web_sources = state.get("web_sources", [])
    combined_sources = internal_sources + web_sources
    return {
        "source": combined_sources
    }
    
MAX_RESEARCH_RETRIES = 1


def route_after_evidence(state: ResearchState) -> str:
    if state.get("evidence_sufficient", False):
        return "generate_answer"
    options = state.get("research_options")
    # Retry only when web research is enabled.
    if options and options.include_web:
        retry_count = state.get("retry_count", 0)
        if retry_count < MAX_RESEARCH_RETRIES:
            return "retry_research"
    return "generate_answer"


def build_research_graph():
    graph = StateGraph(ResearchState)
    graph.add_node( "analyze_query",analyze_research_query,)
    graph.add_node( "retrieve_internal",retrieve_internal_sources,)
    graph.add_node("retrieve_web",retrieve_web_sources,)
    graph.add_node("merge_results", merge_retrieval_results,)
    graph.add_node("evaluate_evidence",evaluate_research_evidence,)
    graph.add_node("refine_queries", refine_research_queries)
    graph.add_node("retry_web", retry_web_research)
    graph.add_node("generate_answer", generate_research_answer)
    graph.add_node("verify_citations",verify_research_citations)
    
    
    # Define a work flow
    graph.add_edge(START, "analyze_query")
    # Fan-out: execute both retrieval nodes concurrently
    graph.add_edge("analyze_query","retrieve_internal",)
    graph.add_edge("analyze_query","retrieve_web",)

    # Fan-in: wait for both retrieval nodes
    graph.add_edge( "retrieve_internal","merge_results", )
    graph.add_edge("retrieve_web","merge_results",)

    # Merge and evaluate
    graph.add_edge("retrieve_internal", "merge_results")
    graph.add_edge("retrieve_web", "merge_results")
    graph.add_edge("merge_results", "evaluate_evidence")
    
    #  conditional  routing
    graph.add_conditional_edges("evaluate_evidence", route_after_evidence, {
        "generate_answer": "generate_answer",
        "retry_research": "refine_queries",
    })
    # Retry workflow
    graph.add_edge("refine_queries", "retry_web")
    graph.add_edge("retry_web", "evaluate_evidence")
    
    graph.add_edge("generate_answer", "verify_citations")
    graph.add_edge("verify_citations", END)
    
    return graph.compile()


research_graph = build_research_graph()
