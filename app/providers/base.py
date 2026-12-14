from abc import ABC, abstractmethod
from typing import Any
from app.schemas.research_schema import ResearchAnswerOutput

class WebSearchProvider(ABC):
    # It act like a checklist for web search provider implementation
    @abstractmethod
    async def search(self, query: str, max_results: int = 5,time_range: str = "any",)-> dict[str, Any]:
        """Search the web and return raw search results."""
        return NotImplementedError
    
    @abstractmethod
    async def extract_content(self, urls: list[str])-> list[dict[str, Any]]:
        """Extract readable content from selected URLs."""
        return NotImplementedError
    

class LLMProvider(ABC):
    @abstractmethod
    async def generate_answer(self, question: str, sources: list[dict[str, Any]])-> ResearchAnswerOutput:
        """Generate a structured, source-grounded research answer."""
        raise NotImplementedError
    

class ProviderError(Exception):
    """Raised when an external provider fails."""
    pass

