from pydantic import BaseModel, Field


class PoemInput(BaseModel):
    poem: str = Field(..., description="The poem submitted by the user")


class PoemSummary(BaseModel):
    summary: str = Field(..., description="A concise summary of the poem")
