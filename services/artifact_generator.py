import json
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path
from typing import Any, Dict, Optional
from prompts import artifacts_v1, artifacts_v2
from prompts.artifacts_v1 import PROMPT_VERSION, build_artifacts_prompt
from schemas.artifacts import (
    ArtifactGenerationResult,
    EngineeringArtifactBundle,
    GenerationRunMetadata,
)
from schemas.multimodal import NormalizedRequirementContext
from typing import Any, Dict, Optional, Union

DEFAULT_OLLAMA_URL = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "qwen3.5:0.8b"


def _call_ollama_chat(
    messages: list[Dict[str, str]],
    model_name: str = DEFAULT_MODEL,
    ollama_url: str = DEFAULT_OLLAMA_URL,
    timeout_seconds: int = 380,
    num_predict: int = 2400,
) -> str:
    payload: Dict[str, Any] = {
        "model": model_name,
        "messages": messages,
        "stream": False,
        "think": False,
        "format": "json",
        "options": {
            "temperature": 0.2,
            "num_predict": num_predict,
        },
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        ollama_url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout_seconds) as resp:
        body = resp.read().decode("utf-8")
    parsed = json.loads(body)
    return parsed["message"]["content"]


def _enforce_run_id_consistency(raw_obj: Dict[str, Any], run_id: str) -> Dict[str, Any]:
    """Ensure every artifact item carries the exact run_id for this generation run."""
    for story in raw_obj.get("user_stories") or []:
        if isinstance(story, dict):
            story["run_id"] = run_id

    for gwt in raw_obj.get("given_when_then") or []:
        if isinstance(gwt, dict):
            gwt["run_id"] = run_id

    for qa in raw_obj.get("qa_test_cases") or []:
        if isinstance(qa, dict):
            qa["run_id"] = run_id

    plan = raw_obj.get("implementation_plan")
    if isinstance(plan, dict):
        plan["run_id"] = run_id

    return raw_obj


def render_artifacts_markdown(bundle: EngineeringArtifactBundle) -> str:
    """Render a validated EngineeringArtifactBundle into readable Markdown."""
    meta = bundle.run_metadata
    lines: list[str] = [
        f"# Engineering Artifacts — Run `{meta.run_id}`",
        "",
        f"- **Created (UTC):** {meta.created_at_utc}",
        f"- **Model:** `{meta.model_name}`",
        f"- **Prompt Version:** `{meta.prompt_version}`",
        f"- **Source Input Mode:** `{meta.source_input_mode}`",
        f"- **Source Summary:** {meta.source_summary}",
        "",
        "## User Stories (PM)",
    ]

    if bundle.user_stories:
        for s in bundle.user_stories:
            lines.append(f"### {s.story_id} (`run_id: {s.run_id}`)")
            lines.append(f"- **Role:** {s.role}")
            lines.append(f"- **Goal:** {s.goal}")
            lines.append(f"- **Benefit:** {s.benefit}")
            if s.acceptance_criteria:
                lines.append("- **Acceptance Criteria:**")
                for ac in s.acceptance_criteria:
                    lines.append(f"  - {ac}")
            lines.append("")
    else:
        lines.append("_No user stories generated._\n")

    lines.append("## Given / When / Then Criteria (QA & Alignment)")
    if bundle.given_when_then:
        for g in bundle.given_when_then:
            lines.append(f"### {g.criterion_id}: {g.scenario} (`run_id: {g.run_id}`)")
            lines.append(f"- **Given:** {g.given}")
            lines.append(f"- **When:** {g.when}")
            lines.append(f"- **Then:** {g.then}")
            lines.append("")
    else:
        lines.append("_No Given/When/Then criteria generated._\n")

    plan = bundle.implementation_plan
    lines.append(f"## Implementation Plan (Developer — `run_id: {plan.run_id}`)")
    for section_name, items in [
        ("Frontend", plan.frontend),
        ("Backend", plan.backend),
        ("Data", plan.data),
        ("APIs", plan.apis),
        ("Dependencies", plan.dependencies),
        ("Risks", plan.risks),
    ]:
        lines.append(f"### {section_name}")
        if items:
            for item in items:
                lines.append(f"- {item}")
        else:
            lines.append("- _None listed_")
        lines.append("")

    lines.append("## QA Test Cases")
    if bundle.qa_test_cases:
        for tc in bundle.qa_test_cases:
            lines.append(
                f"### {tc.case_id} [{tc.category}]: {tc.title} (`run_id: {tc.run_id}`)"
            )
            if tc.steps:
                lines.append("- **Steps:**")
                for idx, step in enumerate(tc.steps, start=1):
                    lines.append(f"  {idx}. {step}")
            lines.append(f"- **Expected Result:** {tc.expected_result}")
            lines.append("")
    else:
        lines.append("_No QA test cases generated._\n")

    lines.extend(
        [
            "## Context-Rich Developer Prompt",
            bundle.developer_prompt,
            "",
            "## Client Progress Update",
            bundle.client_progress_update,
            "",
            "## Release Notes",
            bundle.release_notes,
            "",
        ]
    )
    return "\n".join(lines)


def export_artifacts_files(
    bundle: EngineeringArtifactBundle,
    output_dir: Union[str, Path] = "outputs/artifacts",
) -> tuple[str, str]:
    """Write both JSON and Markdown artifact exports for a run and return their paths."""
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    run_id = bundle.run_metadata.run_id

    json_file = out_path / f"{run_id}.json"
    md_file = out_path / f"{run_id}.md"

    json_file.write_text(bundle.model_dump_json(indent=2), encoding="utf-8")
    md_file.write_text(render_artifacts_markdown(bundle), encoding="utf-8")
    return str(json_file), str(md_file)


def _stringify_cell(val: Any) -> str:
    if isinstance(val, str):
        return val.strip()
    if isinstance(val, (list, dict)):
        return json.dumps(val, ensure_ascii=False)
    return "" if val is None else str(val).strip()


def _normalize_bundle_payload(data: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(data, dict):
        return data

    # Ensure top-level string fields exist as non-empty strings if omitted
    if not str(data.get("developer_prompt") or "").strip():
        data["developer_prompt"] = "Implement the requested feature following project standards and open unknowns."
    if not str(data.get("client_progress_update") or "").strip():
        data["client_progress_update"] = "Draft engineering plan prepared; open requirements and risks flagged for review."
    if not str(data.get("release_notes") or "").strip():
        data["release_notes"] = "Draft release notes: scoped items outlined; pending final verification."

    # Ensure implementation_plan sub-lists are non-empty lists of strings
    plan = data.get("implementation_plan")
    if not isinstance(plan, dict):
        plan = {}
    plan_keys = ["frontend", "backend", "data", "apis", "dependencies", "risks"]
    for key in plan_keys:
        raw_list = plan.get(key)
        if not isinstance(raw_list, list):
            cleaned_items = [_stringify_cell(raw_list)] if raw_list not in (None, "") else []
        else:
            cleaned_items = [s for s in (_stringify_cell(x) for x in raw_list) if s]
        if not cleaned_items:
            cleaned_items = [f"To be clarified/defined for {key} during implementation."]
        plan[key] = cleaned_items
    data["implementation_plan"] = plan

    # Coerce qa_test_cases.expected_result to a string if the model returned a list/dict
    qa_cases = data.get("qa_test_cases")
    if isinstance(qa_cases, list):
        for case in qa_cases:
            if isinstance(case, dict) and "expected_result" in case:
                if not isinstance(case["expected_result"], str):
                    case["expected_result"] = _stringify_cell(case["expected_result"]) or "Expected behavior verified."

    return data

def generate_artifacts(
    context: NormalizedRequirementContext,
    model_name: str = DEFAULT_MODEL,
    ollama_url: str = DEFAULT_OLLAMA_URL,
    output_dir: Optional[Union[str, Path]] = "outputs/artifacts",
    run_id: Optional[str] = None,
    prompt_version: str = "artifacts_v1"
) -> ArtifactGenerationResult:
    """Generate, validate, and optionally export Day 3 engineering artifacts."""
    started_at = time.perf_counter()
    active_run_id = run_id or f"run_{uuid.uuid4().hex[:10]}"
    raw_content: Optional[str] = None

    if not context.summary or not context.summary.strip():
        elapsed = round(time.perf_counter() - started_at, 2)
        return ArtifactGenerationResult(
            ok=False,
            run_id=active_run_id,
            duration_seconds=elapsed,
            error="Invalid context: 'summary' must be non-empty.",
        )
    if prompt_version == "artifacts_v2":
        prompt_mod = artifacts_v2
    elif prompt_version == "artifacts_v1":
        prompt_mod = artifacts_v1   
    else:
        raise ValueError(f"Unsupported prompt_version: {prompt_version}")

    run_meta = GenerationRunMetadata(
        run_id=active_run_id,
        model_name=model_name,
        prompt_version=prompt_mod.PROMPT_VERSION,
        source_input_mode=context.input_mode,
        source_summary=context.summary,
    )

    try:
        messages = prompt_mod.build_artifacts_prompt(context=context, run_meta=run_meta)
        raw_content = _call_ollama_chat(messages=messages, model_name=model_name, ollama_url=ollama_url)

        parsed_json = json.loads(raw_content)
        if not isinstance(parsed_json, dict):
            raise ValueError("Model JSON root must be an object.")

        parsed_json["run_metadata"] = run_meta.model_dump()
        _enforce_run_id_consistency(parsed_json, active_run_id)
 
        parsed_json["run_metadata"] = run_meta.model_dump()
        _enforce_run_id_consistency(parsed_json, active_run_id)
        parsed_json = _normalize_bundle_payload(parsed_json)
        
        bundle = EngineeringArtifactBundle.model_validate(parsed_json)

        json_path: Optional[str] = None
        md_path: Optional[str] = None
        if output_dir is not None:
            json_path, md_path = export_artifacts_files(bundle=bundle, output_dir=output_dir)

        elapsed = round(time.perf_counter() - started_at, 2)
        return ArtifactGenerationResult(
            ok=True,
            run_id=active_run_id,
            duration_seconds=elapsed,
            bundle=bundle,
            json_export_path=json_path,
            markdown_export_path=md_path,
            raw_output=raw_content,
        )

    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError, KeyError, Exception) as exc:
        elapsed = round(time.perf_counter() - started_at, 2)
        return ArtifactGenerationResult(
            ok=False,
            run_id=active_run_id,
            duration_seconds=elapsed,
            error=f"{type(exc).__name__}: {exc}",
            raw_output=raw_content,
        )