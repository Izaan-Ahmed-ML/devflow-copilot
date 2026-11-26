import json
import sys
from pathlib import Path
from typing import Any, Dict, List

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from schemas.multimodal import NormalizedRequirementContext
from services.artifact_generator import generate_artifacts


def _assert_lineage(bundle_dict: Dict[str, Any], expected_run_id: str) -> List[str]:
    errors: List[str] = []

    meta = bundle_dict.get("run_metadata", {})
    if meta.get("run_id") != expected_run_id:
        errors.append(f"run_metadata.run_id mismatch: {meta.get('run_id')} != {expected_run_id}")

    for idx, story in enumerate(bundle_dict.get("user_stories", [])):
        if story.get("run_id") != expected_run_id:
            errors.append(f"user_stories[{idx}].run_id mismatch: {story.get('run_id')}")

    for idx, gwt in enumerate(bundle_dict.get("given_when_then", [])):
        if gwt.get("run_id") != expected_run_id:
            errors.append(f"given_when_then[{idx}].run_id mismatch: {gwt.get('run_id')}")

    plan = bundle_dict.get("implementation_plan", {})
    if plan.get("run_id") != expected_run_id:
        errors.append(f"implementation_plan.run_id mismatch: {plan.get('run_id')}")

    for idx, qa in enumerate(bundle_dict.get("qa_test_cases", [])):
        if qa.get("run_id") != expected_run_id:
            errors.append(f"qa_test_cases[{idx}].run_id mismatch: {qa.get('run_id')}")

    return errors


def run_checks(output_dir: Path = PROJECT_ROOT / "outputs" / "artifacts") -> int:
    results: List[Dict[str, Any]] = []

    # 1. Happy-path check
    happy_ctx = NormalizedRequirementContext(
        input_mode="text_only",
        summary="Users log in with email and password, reset forgotten passwords, and lock accounts after 5 failed attempts.",
        observed_facts=[
            "Email/password login requested",
            "Account lock after 5 failed attempts",
        ],
        assumed_details=["Password reset via email link"],
        absent_or_unclear=["Lockout duration and unlock flow not specified"],
    )

    happy_res = generate_artifacts(happy_ctx, output_dir=output_dir)
    happy_errors: List[str] = []

    if not happy_res.ok:
        happy_errors.append(f"Expected ok=True, got ok=False ({happy_res.error})")
    if not happy_res.json_export_path or not Path(happy_res.json_export_path).exists():
        happy_errors.append("JSON export file missing")
    if not happy_res.markdown_export_path or not Path(happy_res.markdown_export_path).exists():
        happy_errors.append("Markdown export file missing")

    if happy_res.ok and happy_res.json_export_path and Path(happy_res.json_export_path).exists():
        exported_data = json.loads(Path(happy_res.json_export_path).read_text(encoding="utf-8"))
        happy_errors.extend(_assert_lineage(exported_data, happy_res.run_id))

        if not exported_data.get("user_stories"):
            happy_errors.append("user_stories is empty")
        if not exported_data.get("given_when_then"):
            happy_errors.append("given_when_then is empty")
        if not exported_data.get("qa_test_cases"):
            happy_errors.append("qa_test_cases is empty")
        if not str(exported_data.get("developer_prompt", "")).strip():
            happy_errors.append("developer_prompt is empty")
        if not str(exported_data.get("client_progress_update", "")).strip():
            happy_errors.append("client_progress_update is empty")
        if not str(exported_data.get("release_notes", "")).strip():
            happy_errors.append("release_notes is empty")

    results.append(
        {
            "case": "happy_path_auth",
            "passed": len(happy_errors) == 0,
            "run_id": happy_res.run_id,
            "time_s": happy_res.duration_seconds,
            "json": happy_res.json_export_path,
            "md": happy_res.markdown_export_path,
            "detail": "; ".join(happy_errors) if happy_errors else "All checks passed",
        }
    )

    # 2. Invalid/empty summary check
    bad_ctx = NormalizedRequirementContext(input_mode="text_only", summary="   ")
    bad_res = generate_artifacts(bad_ctx, output_dir=None)
    bad_errors: List[str] = []

    if bad_res.ok:
        bad_errors.append("Expected ok=False for whitespace-only summary, got ok=True")
    if not bad_res.error or "summary" not in bad_res.error.lower():
        bad_errors.append(f"Expected summary validation error, got: {bad_res.error}")

    results.append(
        {
            "case": "empty_summary_guard",
            "passed": len(bad_errors) == 0,
            "run_id": bad_res.run_id,
            "time_s": bad_res.duration_seconds,
            "json": bad_res.json_export_path,
            "md": bad_res.markdown_export_path,
            "detail": "; ".join(bad_errors) if bad_errors else bad_res.error,
        }
    )

    print("\n=== Day 3 Verification Summary ===")
    for r in results:
        status = "PASS" if r["passed"] else "FAIL"
        print(
            f"[{status}] {r['case']} | run_id={r['run_id']} | time={r['time_s']}s | {r['detail']}"
        )
        if r["json"]:
            print(f"       JSON: {r['json']}")
        if r["md"]:
            print(f"       MD:   {r['md']}")

    all_passed = all(r["passed"] for r in results)
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(run_checks())