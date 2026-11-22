from typing import List, Literal, Optional
from pydantic import BaseModel, Field


class FeatureItem(BaseModel):
    name: str = Field(..., min_length=1)
    description: str = Field(..., min_length=1)
    priority: Literal["high", "medium", "low"] = "medium"


class UserStoryItem(BaseModel):
    role: str = Field(..., min_length=1)
    goal: str = Field(..., min_length=1)
    benefit: str = Field(default="")


class ProjectSpec(BaseModel):
    project_summary: str = Field(..., min_length=1)
    features: List[FeatureItem] = Field(default_factory=list)
    user_stories: List[UserStoryItem] = Field(default_factory=list)
    assumptions: List[str] = Field(default_factory=list)
    open_questions: List[str] = Field(default_factory=list)


class GenerationResult(BaseModel):
    ok: bool
    model_name: str
    prompt_version: str
    duration_seconds: float
    thinking_used: bool = False
    spec: Optional[ProjectSpec] = None
    error: Optional[str] = None
    raw_output: Optional[str] = None