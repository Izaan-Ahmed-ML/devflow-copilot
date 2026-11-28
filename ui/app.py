from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, Optional

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from schemas.artifacts import EngineeringArtifactBundle
from schemas.multimodal import NormalizedRequirementContext
from services.artifact_generator import DEFAULT_MODEL as ARTIFACT_MODEL
from services.artifact_generator import generate_artifacts
from services.multimodal_analyzer import DEFAULT_VISION_MODEL, analyze_multimodal
from services.project_store import (
    add_artifact_run,
    create_project,
    export_approved_run,
    get_active_run,
    list_projects,
    load_project,
    save_project,
    set_review_status,
    update_run_bundle,
)
from services.spec_generator import DEFAULT_MODEL as SPEC_MODEL
from services.spec_generator import generate_spec

st.set_page_config(page_title="DevFlow Copilot MVP", layout="wide")

EVAL_JSON_PATH = Path("outputs/evals/evaluation_report.json")
EVAL_MD_PATH = Path("outputs/evals/evaluation_report.md")
UPLOAD_DIR = Path("outputs/uploads")


def _format_inline_code(text: str) -> str:
    return text.replace("{", "`{").replace("}", "}`")


def _humanize_label(key: str) -> str:
    return key.replace("_", " ").strip().title()


def _render_any_value(val: Any, indent: int = 0) -> None:
    prefix = "  " * indent
    if val is None or val == "":
        return
    if isinstance(val, str):
        st.markdown(f"{prefix}- {_format_inline_code(val)}")
    elif isinstance(val, (int, float, bool)):
        st.markdown(f"{prefix}- `{val}`")
    elif isinstance(val, list):
        if not val:
            st.caption(f"{prefix}None listed.")
            return
        for item in val:
            if isinstance(item, dict):
                title = (
                    item.get("title")
                    or item.get("name")
                    or item.get("id")
                    or item.get("task")
                    or item.get("component")
                )
                if title:
                    st.markdown(f"{prefix}- **{_format_inline_code(str(title))}**")
                    for k, v in item.items():
                        if k in {"title", "name", "id", "task", "component"} or v in (None, "", []):
                            continue
                        if isinstance(v, (str, int, float, bool)):
                            st.markdown(f"{prefix}  - *{_humanize_label(str(k))}:* {_format_inline_code(str(v))}")
                        else:
                            st.markdown(f"{prefix}  - *{_humanize_label(str(k))}:*")
                            _render_any_value(v, indent=indent + 2)
                else:
                    parts = [
                        f"**{_humanize_label(str(k))}:** {_format_inline_code(str(v))}"
                        for k, v in item.items()
                        if v not in (None, "", [])
                    ]
                    st.markdown(f"{prefix}- " + " | ".join(parts))
            else:
                _render_any_value(item, indent=indent)
    elif isinstance(val, dict):
        for k, v in val.items():
            if v in (None, "", [], {}):
                continue
            if isinstance(v, (str, int, float, bool)):
                st.markdown(f"{prefix}- **{_humanize_label(str(k))}:** {_format_inline_code(str(v))}")
            else:
                st.markdown(f"{prefix}- **{_humanize_label(str(k))}:**")
                _render_any_value(v, indent=indent + 1)


def _render_artifact_bundle(bundle: Dict[str, Any]) -> None:
    st.markdown("#### Engineering Artifact Bundle Preview")
    if not bundle:
        st.caption("No artifact bundle data available.")
        return

    for summary_key in ("executive_summary", "overview", "summary", "architecture_overview", "solution_overview"):
        if isinstance(bundle.get(summary_key), str) and bundle[summary_key].strip():
            st.markdown(f"**{_humanize_label(summary_key)}**")
            st.write(_format_inline_code(bundle[summary_key].strip()))

    rendered_keys = {"executive_summary", "overview", "summary", "architecture_overview", "solution_overview"}
    for key, val in bundle.items():
        if key in rendered_keys or val in (None, "", [], {}):
            continue
        st.markdown(f"**{_humanize_label(str(key))}**")
        _render_any_value(val, indent=0)

    with st.expander("Raw Bundle JSON", expanded=False):
        st.json(bundle)


def _render_multimodal_context(mm: Dict[str, Any]) -> None:
    st.markdown("#### Requirement Context Summary")

    input_mode = mm.get("input_mode")
    if input_mode:
        st.caption(f"Input mode: `{input_mode}`")

    if mm.get("summary"):
        st.write(_format_inline_code(str(mm["summary"])))

    observed = mm.get("observed_facts") or []
    st.markdown("**Observed Facts**")
    if observed:
        for item in observed:
            st.markdown(f"- {_format_inline_code(str(item))}")
    else:
        st.caption("None listed.")

    assumed = mm.get("assumed_details") or []
    st.markdown("**Assumed Details**")
    if assumed:
        for item in assumed:
            st.markdown(f"- {_format_inline_code(str(item))}")
    else:
        st.caption("None listed.")

    unclear = mm.get("absent_or_unclear") or []
    st.markdown("**Missing or Unclear**")
    if unclear:
        for item in unclear:
            st.markdown(f"- {_format_inline_code(str(item))}")
    else:
        st.caption("None listed.")

    ui_elements = mm.get("ui_elements") or []
    st.markdown("**Detected UI Elements**")
    if ui_elements:
        for elem in ui_elements:
            name = _format_inline_code(str(elem.get("component_name", "Unnamed Component")))
            state = elem.get("visible_state")
            interactions = elem.get("interactions") or []
            evidence = elem.get("evidence_note")

            line = f"- **{name}**"
            if state:
                line += f" — *State:* {_format_inline_code(str(state))}"
            st.markdown(line)

            if interactions:
                joined_interactions = ", ".join(_format_inline_code(str(x)) for x in interactions)
                st.markdown(f"  - *Interactions:* {joined_interactions}")
            if evidence:
                st.markdown(f"  - *Evidence:* {_format_inline_code(str(evidence))}")
    else:
        st.caption("No UI elements extracted.")

    with st.expander("Raw JSON", expanded=False):
        st.json(mm)


def _render_project_spec(spec: Dict[str, Any]) -> None:
    st.markdown("#### Structured ProjectSpec")

    if spec.get("project_summary"):
        st.write(_format_inline_code(str(spec["project_summary"])))

    features = spec.get("features") or []
    st.markdown("**Features**")
    if features:
        for feat in features:
            if isinstance(feat, dict):
                fname = _format_inline_code(str(feat.get("name") or feat.get("title") or "Unnamed Feature"))
                priority = feat.get("priority")
                desc = feat.get("description") or feat.get("summary")
                header = f"- **{fname}**"
                if priority:
                    header += f" (`{priority}`)"
                st.markdown(header)
                if desc:
                    st.markdown(f"  - {_format_inline_code(str(desc))}")
            else:
                st.markdown(f"- {_format_inline_code(str(feat))}")
    else:
        st.caption("None listed.")

    stories = spec.get("user_stories") or []
    st.markdown("**User Stories**")
    if stories:
        for story in stories:
            if isinstance(story, dict):
                role = story.get("role")
                goal = story.get("goal")
                benefit = story.get("benefit")
                if role or goal or benefit:
                    role_str = _format_inline_code(str(role or "user"))
                    goal_str = _format_inline_code(str(goal or "complete a task"))
                    line = f"- As a **{role_str}**, I want to **{goal_str}**"
                    if benefit:
                        line += f", so that {_format_inline_code(str(benefit))}"
                    st.markdown(line)
                else:
                    st.markdown(f"- {_format_inline_code(str(story))}")
            else:
                st.markdown(f"- {_format_inline_code(str(story))}")
    else:
        st.caption("None listed.")

    for key, label in [
        ("assumptions", "Assumptions"),
        ("open_questions", "Open Questions"),
        ("acceptance_criteria", "Acceptance Criteria"),
        ("non_functional_requirements", "Non-Functional Requirements"),
    ]:
        items = spec.get(key) or []
        if items:
            st.markdown(f"**{label}**")
            for item in items:
                if isinstance(item, dict):
                    st.markdown(f"- {_format_inline_code(json.dumps(item, ensure_ascii=False))}")
                else:
                    st.markdown(f"- {_format_inline_code(str(item))}")

    known_keys = {
        "project_summary",
        "features",
        "user_stories",
        "assumptions",
        "open_questions",
        "acceptance_criteria",
        "non_functional_requirements",
    }
    extra_keys = [k for k in spec.keys() if k not in known_keys and spec.get(k) not in (None, [], {})]
    if extra_keys:
        st.markdown("**Additional Spec Details**")
        for k in extra_keys:
            val = spec[k]
            if isinstance(val, list):
                st.markdown(f"- **{_format_inline_code(str(k))}:**")
                for sub in val:
                    st.markdown(f"  - {_format_inline_code(str(sub))}")
            else:
                st.markdown(f"- **{_format_inline_code(str(k))}:** {_format_inline_code(str(val))}")

    with st.expander("Raw JSON", expanded=False):
        st.json(spec)


def _save_uploaded_image(uploaded_file: Any) -> Optional[Path]:
    if uploaded_file is None:
        return None
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    suffix = Path(uploaded_file.name).suffix or ".png"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix, dir=UPLOAD_DIR) as tmp:
        shutil.copyfileobj(uploaded_file, tmp)
        return Path(tmp.name)


def _build_context_from_project(project: Dict[str, Any]) -> NormalizedRequirementContext:
    mm = project.get("multimodal_context")
    if isinstance(mm, dict) and mm.get("summary"):
        return NormalizedRequirementContext.model_validate(mm)

    spec = project.get("spec")
    raw_text = (project.get("raw_text") or "").strip()
    if isinstance(spec, dict) and spec.get("project_summary"):
        features = [f.get("name", "") for f in spec.get("features") or [] if isinstance(f, dict)]
        return NormalizedRequirementContext(
            input_mode="combined" if project.get("image_path") else "text_only",
            summary=spec["project_summary"],
            observed_facts=features or ([raw_text] if raw_text else ["Requirement text provided."]),
            assumed_details=list(spec.get("assumptions") or []),
            absent_or_unclear=list(spec.get("open_questions") or []),
            ui_elements=[],
        )

    return NormalizedRequirementContext(
        input_mode="combined" if project.get("image_path") else "text_only",
        summary=raw_text or project.get("name", "Engineering requirement"),
        observed_facts=[raw_text] if raw_text else ["No text provided; image/project context only."],
        assumed_details=[],
        absent_or_unclear=[],
        ui_elements=[],
    )


def _render_eval_dashboard() -> None:
    st.subheader("Day 4 Evaluation Report Summary")
    if EVAL_JSON_PATH.exists():
        report = json.loads(EVAL_JSON_PATH.read_text(encoding="utf-8"))
        st.caption(
            f"Model: `{report.get('model_name', 'N/A')}` | Scenarios: `{report.get('total_scenarios', 'N/A')}` | Runs: `{report.get('total_eval_runs', 'N/A')}`"
        )
        summaries = report.get("summaries") or {}
        cols = st.columns(len(summaries) or 1)
        for idx, (ver, s) in enumerate(summaries.items()):
            with cols[idx]:
                st.markdown(f"**{ver}**")
                st.metric("Schema OK Rate", f"{s.get('schema_ok_rate', 0)}%")
                st.metric("Strict Pass Rate", f"{s.get('pass_rate', 0)}%")
                st.metric("Avg Overall Score", s.get("avg_overall", 0))
                st.json(s.get("failure_counts") or {})

        with st.expander("View evaluation_report.json"):
            st.json(report)
    elif EVAL_MD_PATH.exists():
        st.markdown(EVAL_MD_PATH.read_text(encoding="utf-8"))
    else:
        st.info("No evaluation report found yet under `outputs/evals/`. Run `python evals/run_eval.py` to generate one.")


def main() -> None:
    st.title("DevFlow Copilot — Day 5 MVP")
    st.caption("Local-first requirements-to-artifacts pipeline with mandatory human review and Markdown/JSON export.")

    # Sidebar: Project History & Model Settings
    with st.sidebar:
        st.header("Project History")
        projects = list_projects()
        project_labels = {
            f"{p.get('name')} ({p.get('project_id')})": p.get("project_id")
            for p in projects
        }
        selected_label = st.selectbox(
            "Select existing project",
            options=["-- New Project --"] + list(project_labels.keys()),
        )

        st.divider()
        st.header("Local Ollama Settings")
        spec_model = st.text_input("Spec Model", value=SPEC_MODEL)
        vision_model = st.text_input("Multimodal Model", value=DEFAULT_VISION_MODEL)
        artifact_model = st.text_input("Artifact Model", value=ARTIFACT_MODEL)
        prompt_version = st.selectbox("Artifact Prompt Version", options=["artifacts_v2", "artifacts_v1"], index=0)

    current_project: Optional[Dict[str, Any]] = None
    if selected_label != "-- New Project --":
        pid = project_labels[selected_label]
        current_project = load_project(pid)

    tab_workspace, tab_review, tab_evals = st.tabs(
        ["1. Requirements & Generation", "2. Review, Edit & Export", "3. Evaluation Report"]
    )

    with tab_workspace:
        loaded_proj_id = current_project["project_id"] if current_project else None
        if st.session_state.get("active_form_proj_id") != loaded_proj_id:
            st.session_state["active_form_proj_id"] = loaded_proj_id
            st.session_state["proj_name_input"] = (
                current_project.get("name", "") if current_project else "New Feature Spec"
            )
            st.session_state["proj_notes_input"] = (
                current_project.get("raw_text", "") if current_project else ""
            )

        project_name = st.text_input("Project Name", key="proj_name_input")
        raw_text = st.text_area(
            "Requirement Text / Notes",
            key="proj_notes_input",
            height=160,
        )

        uploaded_img = st.file_uploader("Optional Screenshot / Wireframe / Diagram", type=["png", "jpg", "jpeg", "webp"])

        def _ensure_project() -> Dict[str, Any]:
            img_path_str = current_project.get("image_path") if current_project else None
            saved_img = _save_uploaded_image(uploaded_img)
            if saved_img is not None:
                img_path_str = str(saved_img)

            if current_project is None:
                return create_project(name=project_name, raw_text=raw_text, image_path=img_path_str)

            current_project["name"] = project_name.strip() or current_project["name"]
            current_project["raw_text"] = raw_text
            if img_path_str:
                current_project["image_path"] = img_path_str
            return save_project(current_project)

        col_save, col_mm, col_spec, col_art = st.columns(4)
        with col_save:
            if st.button("Save Project", use_container_width=True):
                proj = _ensure_project()
                st.success(f"Saved `{proj['project_id']}`")
                st.rerun()

        with col_mm:
            if st.button("Analyze Multimodal", use_container_width=True):
                proj = _ensure_project()
                current_project = proj
                with st.spinner("Analyzing requirement text & image..."):
                    mm_res = analyze_multimodal(
                        text_input=proj.get("raw_text", ""),
                        image_path=proj.get("image_path"),
                        model=vision_model,
                    )
                if mm_res.ok and mm_res.context is not None:
                    mm_dict = mm_res.context.model_dump()
                    proj["multimodal_context"] = mm_dict
                    save_project(proj)
                    st.session_state["last_multimodal_context"] = mm_dict
                    st.success(f"Multimodal context extracted ({mm_res.duration_seconds}s) — saved to `{proj['project_id']}`")
                else:
                    st.error(mm_res.error or "Multimodal analysis failed.")

        with col_spec:
            if st.button("Generate Spec", use_container_width=True):
                proj = _ensure_project()
                source_for_spec = proj.get("raw_text", "")
                if not source_for_spec.strip() and isinstance(proj.get("multimodal_context"), dict):
                    source_for_spec = proj["multimodal_context"].get("summary", "")
                with st.spinner("Generating structured ProjectSpec..."):
                    spec_res = generate_spec(raw_text=source_for_spec, model_name=spec_model)
                if spec_res.ok and spec_res.spec is not None:
                    proj["spec"] = spec_res.spec.model_dump()
                    save_project(proj)
                    st.success(f"Spec generated ({spec_res.duration_seconds}s)")
                else:
                    st.error(spec_res.error or "Spec generation failed.")

        with col_art:
            if st.button("Generate Artifacts", type="primary", use_container_width=True):
                proj = _ensure_project()
                ctx = _build_context_from_project(proj)
                with st.spinner("Generating & validating engineering artifact bundle..."):
                    art_res = generate_artifacts(
                        context=ctx,
                        model_name=artifact_model,
                        prompt_version=prompt_version,
                    )
                if art_res.ok and art_res.bundle is not None:
                    add_artifact_run(proj, bundle=art_res.bundle, duration_seconds=art_res.duration_seconds)
                    st.success(f"Artifacts generated: `{art_res.run_id}` ({art_res.duration_seconds}s)")
                    st.rerun()
                else:
                    st.error(art_res.error or "Artifact generation failed.")

        mm_preview = st.session_state.get("last_multimodal_context") or (
            current_project.get("multimodal_context") if current_project else None
        )
        if mm_preview:
            _render_multimodal_context(mm_preview)

        if current_project and current_project.get("spec"):
            _render_project_spec(current_project["spec"])

    with tab_review:
        if not current_project:
            st.info("Create or select a project from the sidebar to review artifacts.")
        else:
            runs = current_project.get("runs") or []
            if not runs:
                st.info("No artifact runs yet for this project. Generate artifacts in Tab 1.")
            else:
                run_ids = [r["run_id"] for r in runs]
                default_idx = run_ids.index(current_project["active_run_id"]) if current_project.get("active_run_id") in run_ids else len(run_ids) - 1
                chosen_run_id = st.selectbox("Select Artifact Run", options=run_ids, index=default_idx)
                current_project["active_run_id"] = chosen_run_id
                save_project(current_project)

                active_run = get_active_run(current_project) or {}
                status = active_run.get("review_status", "in_review")
                reviewed_flag = bool(active_run.get("reviewed_by_human", False))

                st.markdown(
                    f"**Run ID:** `{chosen_run_id}` | **Status:** `{status}` | **Human Reviewed:** `{reviewed_flag}`"
                )

                # Regenerate button
                if st.button("Regenerate Bundle"):
                    ctx = _build_context_from_project(current_project)
                    with st.spinner("Regenerating engineering artifacts..."):
                        regen_res = generate_artifacts(
                            context=ctx,
                            model_name=artifact_model,
                            prompt_version=prompt_version,
                        )
                    if regen_res.ok and regen_res.bundle is not None:
                        add_artifact_run(current_project, bundle=regen_res.bundle, duration_seconds=regen_res.duration_seconds)
                        st.success(f"Generated new run `{regen_res.run_id}`")
                        st.rerun()
                    else:
                        st.error(regen_res.error or "Regeneration failed.")

                bundle_dict = active_run.get("bundle") or {}
                _render_artifact_bundle(bundle_dict)

                # Inline JSON editor for human review/editing
                bundle_json_str = json.dumps(bundle_dict, indent=2, ensure_ascii=False)
                edited_json_str = st.text_area("Edit Artifact Bundle (JSON)", value=bundle_json_str, height=340)
                reviewer_notes = st.text_input(
                    "Reviewer Notes",
                    value=active_run.get("reviewer_notes", ""),
                    placeholder="Optional notes on edits, unknowns, or approval decision...",
                )
                human_check = st.checkbox(
                    "I have manually reviewed this artifact bundle for accuracy, unknowns, and scope.",
                    value=reviewed_flag,
                )

                c_save_edit, c_approve, c_reject = st.columns(3)
                with c_save_edit:
                    if st.button("Save Edits", use_container_width=True):
                        try:
                            parsed_edit = json.loads(edited_json_str)
                            update_run_bundle(
                                current_project,
                                run_id=chosen_run_id,
                                updated_bundle_dict=parsed_edit,
                                reviewer_notes=reviewer_notes,
                            )
                            st.success("Edits validated and saved.")
                            st.rerun()
                        except Exception as exc:
                            st.error(f"Invalid edit payload: {exc}")

                with c_approve:
                    if st.button("Approve", type="primary", use_container_width=True):
                        try:
                            if human_check and not active_run.get("reviewed_by_human"):
                                active_run["reviewed_by_human"] = True
                                save_project(current_project)
                            set_review_status(
                                current_project,
                                run_id=chosen_run_id,
                                status="approved",
                                reviewer_notes=reviewer_notes,
                            )
                            st.success("Artifact bundle approved.")
                            st.rerun()
                        except Exception as exc:
                            st.error(str(exc))

                with c_reject:
                    if st.button("Reject", use_container_width=True):
                        try:
                            set_review_status(
                                current_project,
                                run_id=chosen_run_id,
                                status="rejected",
                                reviewer_notes=reviewer_notes,
                            )
                            st.warning("Artifact bundle marked as rejected.")
                            st.rerun()
                        except Exception as exc:
                            st.error(str(exc))

                st.divider()
                st.subheader("Export Approved Artifacts")
                if status != "approved":
                    st.warning("Human approval is mandatory before exporting approved Markdown and JSON deliverables.")
                else:
                    if st.button("Prepare Approved Markdown & JSON Export"):
                        try:
                            exported = export_approved_run(current_project, run_id=chosen_run_id)
                            st.success(f"Exported to `{exported['json_path']}` and `{exported['md_path']}`")
                            st.download_button(
                                label="Download Approved Markdown (.md)",
                                data=exported["md_content"],
                                file_name=f"{chosen_run_id}_approved.md",
                                mime="text/markdown",
                            )
                            st.download_button(
                                label="Download Approved JSON (.json)",
                                data=exported["json_content"],
                                file_name=f"{chosen_run_id}_approved.json",
                                mime="application/json",
                            )
                        except Exception as exc:
                            st.error(str(exc))

    with tab_evals:
        _render_eval_dashboard()


if __name__ == "__main__":
    main()