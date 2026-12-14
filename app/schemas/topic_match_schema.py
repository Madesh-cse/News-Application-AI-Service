from pydantic import BaseModel, Field, ConfigDict

class ArticleInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: str = Field(min_length=3, max_length=500)
    description: str = Field(default="", max_length=2000)
    content: str = Field(default="", max_length=15000)
    category: str = Field(default="", max_length=100)


class TopicCandidate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    topic_id: str = Field(min_length=1)
    topic: str = Field(min_length=2, max_length=100)
    keywords: list[str] = Field(default_factory=list, max_length=15)


class TopicMatchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    article: ArticleInput
    topics: list[TopicCandidate] = Field(min_length=1, max_length=100)


class MatchedTopic(BaseModel):
    topic_id: str
    topic: str


class TopicMatchResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")
    matched_topics: list[MatchedTopic]
    relevance_score: int = Field(ge=0, le=100)
    match_reason: str = Field(min_length=1, max_length=500)
