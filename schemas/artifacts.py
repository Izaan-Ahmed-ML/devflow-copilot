from datetime import datetime, timezone
from typing import Any, List, Optional
from pydantic import BaseModel, Field, field_validator


def _coerce_str(v: Any) -> str:
    if v is None:
        return ""
    if isinstance(v, list):
        return "\n".join(str(item).strip() for item in v if item is not None and str(item).strip())
    return str(v).strip()


def _coerce_list_of_str(v: Any) -> List[str]:
    if v is None:
        return []
    if isinstance(v, str):
        cleaned = v.strip()
        return [cleaned] if cleaned else []
    if isinstance(v, list):
        out: List[str] = []
        for item in v:
            if item is None:
                continue
            text = str(item).strip()
            if text:
                out.append(text)
        return out
    text = str(v).strip()
    return [text] if text else []


class GenerationRunMetadata(BaseModel):
    run_id: str = Field(..., min_length=1)
    created_at_utc: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    model_name: str = Field(..., min_length=1)
    prompt_version: str = Field(..., min_length=1)
    source_input_mode: str = Field(
        default="text_only", description="text_only | image_only | combined"
    )
    source_summary: str = Field(default="")


class UserStoryArtifact(BaseModel):
    run_id: str = Field(..., min_length=1)
    story_id: str = Field(..., min_length=1)
    role: str = Field(..., min_length=1)
    goal: str = Field(..., min_length=1)
    benefit: str = Field(..., min_length=1)
    acceptance_criteria: List[str] = Field(default_factory=list)


    @field_validator("role", mode="before")
    @classmethod
    def _clean_role(cls, v: Any) -> str:
        text = _coerce_str(v)
        if not text or "<role>" in text.lower() or text.lower() in {"as a", "role", "none", "n/a"}:
            return "Registered User"
        return text

    @field_validator("acceptance_criteria", mode="before")
    @classmethod
    def _coerce_ac(cls, v: Any) -> List[str]:
        return _coerce_list_of_str(v)


class GivenWhenThenCriterion(BaseModel):
    run_id: str = Field(..., min_length=1)
    criterion_id: str = Field(..., min_length=1)
    scenario: str = Field(..., min_length=1)
    given: str = Field(..., min_length=1)
    when: str = Field(..., min_length=1)
    then: str = Field(..., min_length=1)


class ImplementationPlanArtifact(BaseModel):
    run_id: str = Field(..., min_length=1)
    frontend: List[str] = Field(default_factory=list)
    backend: List[str] = Field(default_factory=list)
    data: List[str] = Field(default_factory=list)
    apis: List[str] = Field(default_factory=list)
    dependencies: List[str] = Field(default_factory=list)
    risks: List[str] = Field(default_factory=list)

    @field_validator(
        "frontend", "backend", "data", "apis", "dependencies", "risks", mode="before"
    )
    @classmethod
    def _coerce_plan_lists(cls, v: Any) -> List[str]:
        return _coerce_list_of_str(v)


class QATestCaseArtifact(BaseModel):
    run_id: str = Field(..., min_length=1)
    case_id: str = Field(..., min_length=1)
    category: str = Field(default="positive", description="positive | negative | edge")
    title: str = Field(..., min_length=1)
    steps: List[str] = Field(default_factory=list)
    expected_result: str = Field(..., min_length=1)

    @field_validator("steps", mode="before")
    @classmethod
    def _coerce_steps(cls, v: Any) -> List[str]:
        return _coerce_list_of_str(v)


class EngineeringArtifactBundle(BaseModel):
    run_metadata: GenerationRunMetadata
    user_stories: List[UserStoryArtifact] = Field(default_factory=list)
    given_when_then: List[GivenWhenThenCriterion] = Field(default_factory=list)
    implementation_plan: ImplementationPlanArtifact
    qa_test_cases: List[QATestCaseArtifact] = Field(default_factory=list)
    developer_prompt: str = Field(..., min_length=1)
    client_progress_update: str = Field(..., min_length=1)
    release_notes: str = Field(..., min_length=1)

    @field_validator("developer_prompt", "client_progress_update", "release_notes", mode="before")
    @classmethod
    def _coerce_text_fields(cls, v: Any) -> str:
        return _coerce_str(v)


class ArtifactGenerationResult(BaseModel):
    ok: bool
    run_id: Optional[str] = None
    duration_seconds: float
    bundle: Optional[EngineeringArtifactBundle] = None
    json_export_path: Optional[str] = None
    markdown_export_path: Optional[str] = None
    error: Optional[str] = None
    raw_output: Optional[str] = None