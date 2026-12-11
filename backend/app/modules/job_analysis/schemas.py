from pydantic import BaseModel, Field


class Requirement(BaseModel):
    name: str
    importance: str = Field(pattern="^(required|preferred)$")
    category: str
    description: str


class JobRequirements(BaseModel):
    role: str
    requirements: list[Requirement] = Field(min_length=1, max_length=30)
