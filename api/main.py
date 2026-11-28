from __future__ import annotations
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
import shutil
import tempfile
from pathlib import Path
from typing import Any, Dict, Optional

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from pydantic import BaseModel

from schemas.multimodal import NormalizedRequirementContext
from services.artifact_generator import DEFAULT_MODEL as ARTIFACT_MODEL
from services.artifact_generator import generate_artifacts
from services.multimodal_analyzer import DEFAULT_VISION_MODEL, analyze_multimodal
from services.project_store import (
    add_artifact_run,
    create_project,
    export_approved_run,
    list_projects,
    load_project,
    set_review_status,
    update_run_bundle,
)
from services.spec_generator import DEFAULT_MODEL as SPEC_MODEL
from services.spec_generator import generate_spec

app = FastAPI(title="DevFlow Copilot API", version="0.5.0")

UPLOAD_DIR = Path("outputs/uploads")


class CreateProjectRequest(BaseModel):
    name: str
    raw_text: str = ""
    image_path: Optional[str] = None


class GenerateSpecRequest(BaseModel):
    raw_text: str
    model_name: str = SPEC_MODEL


class GenerateArtifactsRequest(BaseModel):
    context: Dict[str, Any]
    model_name: str = ARTIFACT_MODEL
    prompt_version: str = "artifacts_v2"


class ReviewActionRequest(BaseModel):
    run_id: str
    status: str
    reviewer_notes: str = ""


class EditBundleRequest(BaseModel):
    run_id: str
    bundle: Dict[str, Any]
    reviewer_notes: Optional[str] = None


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.get("/projects")
def get_projects() -> Dict[str, Any]:
    return {"projects": list_projects()}


@app.post("/projects")
def post_project(req: CreateProjectRequest) -> Dict[str, Any]:
    return create_project(name=req.name, raw_text=req.raw_text, image_path=req.image_path)


@app.get("/projects/{project_id}")
def get_project_detail(project_id: str) -> Dict[str, Any]:
    proj = load_project(project_id)
    if not proj:
        raise HTTPException(status_code=404, detail="Project not found")
    return proj


@app.post("/multimodal/analyze")
async def post_multimodal(
    text_input: str = Form(""),
    model_name: str = Form(DEFAULT_VISION_MODEL),
    image: Optional[UploadFile] = File(None),
) -> Dict[str, Any]:
    saved_image_path: Optional[Path] = None
    if image is not None and image.filename:
        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
        suffix = Path(image.filename).suffix or ".png"
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix, dir=UPLOAD_DIR) as tmp:
            shutil.copyfileobj(image.file, tmp)
            saved_image_path = Path(tmp.name)

    result = analyze_multimodal(
        text_input=text_input,
        image_path=saved_image_path,
        model=model_name,
    )
    return {
        "result": result.model_dump(),
        "saved_image_path": str(saved_image_path) if saved_image_path else None,
    }


@app.post("/spec/generate")
def post_generate_spec(req: GenerateSpecRequest) -> Dict[str, Any]:
    result = generate_spec(raw_text=req.raw_text, model_name=req.model_name)
    return result.model_dump()


@app.post("/projects/{project_id}/artifacts/generate")
def post_project_artifacts(project_id: str, req: GenerateArtifactsRequest) -> Dict[str, Any]:
    proj = load_project(project_id)
    if not proj:
        raise HTTPException(status_code=404, detail="Project not found")

    try:
        ctx = NormalizedRequirementContext.model_validate(req.context)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Invalid requirement context: {exc}")

    res = generate_artifacts(
        context=ctx,
        model_name=req.model_name,
        prompt_version=req.prompt_version,
    )
    if not res.ok or res.bundle is None:
        raise HTTPException(status_code=422, detail=res.error or "Artifact generation failed")

    updated_proj = add_artifact_run(proj, bundle=res.bundle, duration_seconds=res.duration_seconds)
    return {"project": updated_proj, "generation": res.model_dump()}


@app.post("/projects/{project_id}/artifacts/edit")
def post_edit_bundle(project_id: str, req: EditBundleRequest) -> Dict[str, Any]:
    proj = load_project(project_id)
    if not proj:
        raise HTTPException(status_code=404, detail="Project not found")
    try:
        updated = update_run_bundle(
            proj,
            run_id=req.run_id,
            updated_bundle_dict=req.bundle,
            reviewer_notes=req.reviewer_notes,
        )
        return {"project": updated}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/projects/{project_id}/artifacts/review")
def post_review_status(project_id: str, req: ReviewActionRequest) -> Dict[str, Any]:
    proj = load_project(project_id)
    if not proj:
        raise HTTPException(status_code=404, detail="Project not found")
    try:
        updated = set_review_status(
            proj,
            run_id=req.run_id,
            status=req.status,
            reviewer_notes=req.reviewer_notes,
        )
        return {"project": updated}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/projects/{project_id}/artifacts/export")
def post_export_approved(project_id: str, run_id: str) -> Dict[str, Any]:
    proj = load_project(project_id)
    if not proj:
        raise HTTPException(status_code=404, detail="Project not found")
    try:
        return export_approved_run(proj, run_id=run_id)
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))