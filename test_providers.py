
from app.providers.base import WebSearchProvider, LLMProvider
from app.providers.tavily_provider import TavilyProvider
from app.providers.openai_provider import OpenAIProvider


# Test 1: Tavily provider implements the web interface
tavily = TavilyProvider()

assert isinstance(tavily, WebSearchProvider)

print("Test 1 passed: Tavily implements WebSearchProvider")


# Test 2: OpenAI provider implements the LLM interface
openai = OpenAIProvider()

assert isinstance(openai, LLMProvider)

print("Test 2 passed: OpenAI implements LLMProvider")


# Test 3: Both providers expose their required methods
assert callable(tavily.search)
assert callable(tavily.extract_content)
assert callable(openai.generate_answer)

print("Test 3 passed: Required provider methods exist")
