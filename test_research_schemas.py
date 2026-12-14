
from pydantic import ValidationError

from app.schemas.research_schema import (
    ResearchOptions,
    InternalArticleInput,
    ResearchRequest,
    ResearchSource,
    SourceType,
)


# Test 1: Valid research options
options = ResearchOptions(
    include_internal=True,
    include_web=True,
    max_internal_sources=5,
    max_web_sources=5,
    time_range="year",
)

print("Test 1 passed:", options)


# Test 2: Valid internal article
article = InternalArticleInput(
    article_id="674abc123456789012345678",
    title="RBI Keeps Repo Rate Unchanged",
    content="The Reserve Bank of India announced its monetary policy decision. " * 3,
    slug="rbi-keeps-repo-rate-unchanged",
)

print("Test 2 passed:", article.title)


# Test 3: Valid normalized web source
source = ResearchSource(
    source_id="web_a81f",
    source_type=SourceType.WEB,
    title="RBI Monetary Policy Announcement",
    content="The RBI announced its latest monetary policy decision.",
    url="https://example.com/rbi-policy",
    relevance_score=0.91,
)

print("Test 3 passed:", source.source_id)


# Test 4: Valid research request
request = ResearchRequest(
    question="How do RBI rate decisions affect India's economy?",
    research_options=options,
    internal_sources=[article],
)

print("Test 4 passed:", request.question)


# Test 5: Invalid request — both sources disabled
try:
    ResearchOptions(
        include_internal=False,
        include_web=False,
    )
    print("Test 5 failed")
except ValidationError:
    print("Test 5 passed: Invalid source selection rejected")


# Test 6: Invalid article ID
try:
    InternalArticleInput(
        article_id="invalid-id",
        title="Test article",
        content="This is some sufficiently long article content for validation.",
        slug="test-article",
    )
    print("Test 6 failed")
except ValidationError:
    print("Test 6 passed: Invalid article ID rejected")

# Test 7: Internal articles rejected when internal research is disabled
try:
    ResearchRequest(
        question="How does India's economy work?",
        research_options=ResearchOptions(
            include_internal=False,
            include_web=True,
        ),
        internal_sources=[article],
    )
    raise AssertionError("Test 7 failed")

except ValidationError:
    print("Test 7 passed: Disabled internal source rejected")