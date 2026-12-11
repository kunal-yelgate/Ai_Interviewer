from datetime import datetime
from pydantic import BaseModel, Field


class WorkspaceCreate(BaseModel):
    role_title: str = Field(min_length=2, max_length=150)
    company_name: str = Field(default="", max_length=150)
    job_description: str = Field(min_length=100, max_length=30000)
    experience_level: str = Field(default="entry-level")


class WorkspaceUpdate(BaseModel):
    role_title: str | None = Field(default=None, min_length=2, max_length=150)
    company_name: str | None = Field(default=None, max_length=150)
    job_description: str | None = Field(default=None, min_length=100, max_length=30000)
    experience_level: str | None = None


class WorkspaceResponse(BaseModel):
    id: str
    role_title: str
    company_name: str
    job_description: str
    experience_level: str
    created_at: datetime
    updated_at: datetime
