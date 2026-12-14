from app.providers.openai_provider import OpenAIProvider
from app.schemas.topic_match_schema import (TopicMatchRequest,TopicMatchResponse,)


class TopicMatchService:
    def __init__(self):
        self.openai_provider = OpenAIProvider()
    async def match_article_to_topics( self,request: TopicMatchRequest, ) -> TopicMatchResponse:
        article_data = request.article.model_dump()
        topics_data = [
            topic.model_dump()
            for topic in request.topics
        ]
        result = await self.openai_provider.match_topics(article=article_data,topics=topics_data,)
        return result


topic_match_service = TopicMatchService()
