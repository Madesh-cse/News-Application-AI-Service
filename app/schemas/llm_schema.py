from pydantic import BaseModel, Field


class ArticleSummariesOutput(BaseModel):
    short: str = Field(
        description="A concise summary of approximately 40 to 60 words."
    )
    medium: str = Field(
        description="A balanced summary of approximately 80 to 120 words."
    )
    detailed: str = Field(
        description="A detailed summary of approximately 150 to 200 words."
    )


class ImportantTermOutput(BaseModel):
    term: str = Field(description="The technical or important term")
    meaning: str = Field(description="A simple, accurate definition")


class NewsExplanationOutput(BaseModel):
    headline: str = Field(description="A concise headline describing the explanation")
    explanation: str = Field(description="The article explanation for the selected audience")
    summaries: ArticleSummariesOutput
    key_takeaways: list[str] = Field(
        min_length=3,
        max_length=10,
        description="Three to ten important article takeaways"
    )
    important_terms: list[ImportantTermOutput] = Field(
        description="Important terminology from the article"
    )
    limitations: list[str] = Field(
        description="Missing information, uncertainty or limitations"
    )
