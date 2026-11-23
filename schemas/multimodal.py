from typing import Any, List, Optional
from pydantic import BaseModel, Field, field_validator


class UIEvidenceItem(BaseModel):
    component_name: str = Field(..., min_length=1)
    visible_state: Optional[str] = None
    interactions: List[str] = Field(default_factory=list)
    source: str = Field(default="image", description="image | text | combined")
    evidence_note: str = Field(..., min_length=1)

    @field_validator("interactions", mode="before")
    @classmethod
    def _coerce_interactions_to_list(cls, v: Any) -> List[str]:
        if v is None:
            return []
        if isinstance(v, str):
            s = v.strip()
            return [s] if s else []
        return v


class NormalizedRequirementContext(BaseModel):
    input_mode: str = Field(..., description="text_only | image_only | combined")
    summary: str = Field(..., min_length=1)
    observed_facts: List[str] = Field(default_factory=list)
    assumed_details: List[str] = Field(default_factory=list)
    absent_or_unclear: List[str] = Field(default_factory=list)
    ui_elements: List[UIEvidenceItem] = Field(default_factory=list)

    @field_validator("observed_facts", "assumed_details", "absent_or_unclear", mode="before")
    @classmethod
    def _coerce_str_to_list(cls, v: Any) -> List[str]:
        if v is None:
            return []
        if isinstance(v, str):
            s = v.strip()
            return [s] if s else []
        return v


class MultimodalAnalysisResult(BaseModel):
    ok: bool
    model_name: str
    prompt_version: str
    duration_seconds: float
    context: Optional[NormalizedRequirementContext] = None
    error: Optional[str] = None
    raw_output: Optional[str] = None