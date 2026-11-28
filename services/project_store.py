from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from schemas.artifacts import EngineeringArtifactBundle
from services.artifact_generator import export_artifacts_files, render_artifacts_markdown

PROJECTS_DIR = Path("outputs/projects")
VALID_STATES = {"draft", "in_review", "approved", "rejected"}


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _project_path(project_id: str, base_dir: Path = PROJECTS_DIR) -> Path:
    safe_id = Path(project_id).name
    return base_dir / f"{safe_id}.json"


def create_project(
    name: str,
    raw_text: str = "",
    image_path: Optional[str] = None,
    base_dir: Path = PROJECTS_DIR,
) -> Dict[str, Any]:
    base_dir.mkdir(parents=True, exist_ok=True)
    project_id = f"proj_{uuid.uuid4().hex[:8]}"
    record: Dict[str, Any] = {
        "project_id": project_id,
        "name": name.strip() or f"Project {project_id}",
        "created_at_utc": _now_iso(),
        "updated_at_utc": _now_iso(),
        "raw_text": raw_text,
        "image_path": image_path,
        "multimodal_context": None,
        "spec": None,
        "runs": [],
        "active_run_id": None,
    }
    save_project(record, base_dir=base_dir)
    return record


def save_project(record: Dict[str, Any], base_dir: Path = PROJECTS_DIR) -> Dict[str, Any]:
    base_dir.mkdir(parents=True, exist_ok=True)
    record["updated_at_utc"] = _now_iso()
    path = _project_path(record["project_id"], base_dir=base_dir)
    path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    return record


def load_project(project_id: str, base_dir: Path = PROJECTS_DIR) -> Optional[Dict[str, Any]]:
    path = _project_path(project_id, base_dir=base_dir)
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def list_projects(base_dir: Path = PROJECTS_DIR) -> List[Dict[str, Any]]:
    if not base_dir.exists():
        return []
    projects: List[Dict[str, Any]] = []
    for file in sorted(base_dir.glob("proj_*.json"), key=lambda p: p.stat().st_mtime, reverse=True):
        try:
            projects.append(json.loads(file.read_text(encoding="utf-8")))
        except Exception:
            continue
    return projects


def add_artifact_run(
    project: Dict[str, Any],
    bundle: EngineeringArtifactBundle,
    duration_seconds: float,
    base_dir: Path = PROJECTS_DIR,
) -> Dict[str, Any]:
    run_id = bundle.run_metadata.run_id
    entry: Dict[str, Any] = {
        "run_id": run_id,
        "created_at_utc": bundle.run_metadata.created_at_utc,
        "duration_seconds": duration_seconds,
        "review_status": "in_review",
        "reviewed_by_human": False,
        "reviewer_notes": "",
        "bundle": bundle.model_dump(),
        "exported_json": None,
        "exported_md": None,
    }
    runs = [r for r in project.get("runs", []) if r.get("run_id") != run_id]
    runs.append(entry)
    project["runs"] = runs
    project["active_run_id"] = run_id
    return save_project(project, base_dir=base_dir)


def get_active_run(project: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    runs = project.get("runs") or []
    if not runs:
        return None
    active_id = project.get("active_run_id")
    for r in runs:
        if r.get("run_id") == active_id:
            return r
    return runs[-1]


def update_run_bundle(
    project: Dict[str, Any],
    run_id: str,
    updated_bundle_dict: Dict[str, Any],
    reviewer_notes: Optional[str] = None,
    base_dir: Path = PROJECTS_DIR,
) -> Dict[str, Any]:
    validated = EngineeringArtifactBundle.model_validate(updated_bundle_dict)
    for r in project.get("runs", []):
        if r.get("run_id") == run_id:
            r["bundle"] = validated.model_dump()
            r["reviewed_by_human"] = True
            if reviewer_notes is not None:
                r["reviewer_notes"] = reviewer_notes
            if r.get("review_status") == "approved":
                r["review_status"] = "in_review"
            break
    return save_project(project, base_dir=base_dir)


def set_review_status(
    project: Dict[str, Any],
    run_id: str,
    status: str,
    reviewer_notes: str = "",
    base_dir: Path = PROJECTS_DIR,
) -> Dict[str, Any]:
    if status not in VALID_STATES:
        raise ValueError(f"Invalid review status '{status}'. Expected one of {sorted(VALID_STATES)}")
    for r in project.get("runs", []):
        if r.get("run_id") == run_id:
            if status == "approved" and not r.get("reviewed_by_human", False):
                raise ValueError("Human review must be confirmed before marking an artifact bundle as approved.")
            r["review_status"] = status
            r["reviewed_by_human"] = True
            if reviewer_notes:
                r["reviewer_notes"] = reviewer_notes
            break
    return save_project(project, base_dir=base_dir)


def export_approved_run(
    project: Dict[str, Any],
    run_id: str,
    export_dir: Path = Path("outputs/artifacts/approved"),
    base_dir: Path = PROJECTS_DIR,
) -> Dict[str, str]:
    target_run = next((r for r in project.get("runs", []) if r.get("run_id") == run_id), None)
    if target_run is None:
        raise KeyError(f"Run '{run_id}' not found in project.")
    if target_run.get("review_status") != "approved":
        raise PermissionError("Only 'approved' artifact bundles can be exported as approved deliverables.")

    bundle = EngineeringArtifactBundle.model_validate(target_run["bundle"])
    json_path, md_path = export_artifacts_files(bundle=bundle, output_dir=export_dir)
    md_content = render_artifacts_markdown(bundle)
    json_content = bundle.model_dump_json(indent=2)

    target_run["exported_json"] = json_path
    target_run["exported_md"] = md_path
    save_project(project, base_dir=base_dir)

    return {
        "json_path": json_path,
        "md_path": md_path,
        "json_content": json_content,
        "md_content": md_content,
    }   