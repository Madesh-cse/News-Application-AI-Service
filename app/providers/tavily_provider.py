from typing import Any
from tavily import AsyncTavilyClient #type: ignore
from app.core.config import settings
from app.providers.base import WebSearchProvider, ProviderError

class TavilyProvider(WebSearchProvider):
    def __init__(self):
        self.client = AsyncTavilyClient(api_key=settings.TAVILY_API_KEY)
    
    async def search(self, query: str, max_results: int = 5, time_range: str = "any")-> list[dict[str, Any]]:
        try:
            search_options: dict[str, Any] = {
                "query": query,
                "max_results": max_results,
                "search_depth": "advanced",
                "topic": "general",
                "include_images": True,
                "include_image_descriptions": True,
            }
            if time_range != "any":
                search_options["time_range"] = time_range
            response = await self.client.search(**search_options)
            return {
                "results": response.get("results", []),
                "images": response.get("images", []),
            }
        except Exception as exc:
            raise ProviderError(f"Error occurred while searching with Tavily: {exc}") from exc
        
    async def extract_content(self, urls: list[str])-> list[dict[str, Any]]:
        if not urls:
            return []
        try:
            response = await self.client.extract(urls=urls)
            return response.get("results", [])
        except Exception as exc:
            raise ProviderError(f"Error occurred while extracting with Tavily: {exc}") from exc
