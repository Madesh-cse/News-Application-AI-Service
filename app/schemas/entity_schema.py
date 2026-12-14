from typing import Literal
from pydantic import BaseModel, Field


EntityType = Literal["PERSON","ORGANIZATION","COMPANY","COUNTRY","LOCATION","DATE","MONEY","PERCENTAGE",]

class ExtractedEntity(BaseModel):
    name: str = Field(
        description="The exact entity text found in the article."
    )

    entity_type: EntityType = Field(
        description="The category of the extracted entity."
    )

    context: str = Field(
        description="A short explanation of the entity's role in the article."
    )

    evidence: str = Field(
        description="A supporting phrase copied from the supplied article."
    )


class EntityExtractionOutput(BaseModel):
    entities: list[ExtractedEntity] = Field(
        description=(
            "All relevant entities explicitly supported by the article. "
            "Return an empty list if none are found."
        )
    )


class EntityExtractionRequest(BaseModel):
    title: str = Field(min_length=5, max_length=300)
    description: str = Field(min_length=10, max_length=2000)
    content: str = Field(min_length=50, max_length=15000)


class EntityExtractionResponse(BaseModel):
    success: bool
    count: int
    entities: list[ExtractedEntity]