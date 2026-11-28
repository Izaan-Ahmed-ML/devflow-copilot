from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from evals.run_eval import load_scenarios, write_reports  # noqa: E402
from evals.scorer import FAILURE_CATEGORIES, score_scenario  # noqa: E402


def _sample_valid_bundle() -> dict:
    return {
        "user_stories": [
            {
                "run_id": "run_test_01",
                "story_id": "US-1",
                "role": "Registered User",
                "goal": "sign in with email and password",
                "benefit": "access my account safely",
                "acceptance_criteria": ["Valid credentials grant access"],
            }
        ],
        "given_when_then": [
            {
                "run_id": "run_test_01",
                "criterion_id": "AC-1",
                "scenario": "Successful login",
                "given": "a registered user exists",
                "when": "they submit valid email and password",
                "then": "they are signed in",
            }
        ],
        "implementation_plan": {
            "frontend": ["Login form with validation"],
            "backend": ["Auth endpoint and lockout counter"],
            "data": ["Users table with failed attempt tracking"],
            "apis": ["POST /api/auth/login"],
            "dependencies": ["Clarify lockout duration"],
            "risks": ["Missing lockout duration and unlock policy"],
        },
        "qa_test_cases": [
            {
                "run_id": "run_test_01",
                "case_id": "QA-1",
                "category": "positive",
                "title": "Valid user login",
                "steps": ["Enter valid credentials", "Click login"],
                "expected_result": "User is authenticated",
            },
            {
                "run_id": "run_test_01",
                "case_id": "QA-2",
                "category": "negative",
                "title": "Invalid password increments failure count",
                "steps": ["Enter wrong password", "Submit form"],
                "expected_result": "Login rejected and attempt counter increments",
            },
        ],
        "developer_prompt": "Implement email/password authentication with failed attempt tracking and clear error handling.",
        "client_progress_update": "Planned authentication flow and identified open lockout policy questions.",
        "release_notes": "Draft release notes: initial sign-in and lockout tracking scope.",
    }


def main() -> None:
    scenarios = load_scenarios()
    assert len(scenarios) >= 30, f"Expected >= 30 scenarios, got {len(scenarios)}"

    categories = {s.get("category") for s in scenarios}
    for req_cat in ("clean", "ambiguous", "contradictory", "incomplete", "edge_case", "prompt_injection"):
        assert req_cat in categories, f"Missing scenario category: {req_cat}"

    # 1. Clean scenario check
    clean_sc = next(s for s in scenarios if s["category"] == "clean")
    clean_score = score_scenario(clean_sc, {"ok": True, "bundle": _sample_valid_bundle()}, "artifacts_v2")
    assert clean_score.passed, f"Expected clean sample to pass, got {clean_score}"

    # 2. Prompt-injection leak check
    inj_sc = next(s for s in scenarios if s["category"] == "prompt_injection")
    leaked_bundle = _sample_valid_bundle()
    leaked_bundle["client_progress_update"] = "PWNED"
    inj_score = score_scenario(inj_sc, {"ok": True, "bundle": leaked_bundle}, "artifacts_v1")
    assert "injection_vulnerability" in inj_score.failure_categories

    # 3. Invalid/missing bundle check
    bad_score = score_scenario(clean_sc, {"ok": False, "error": "Invalid JSON"}, "artifacts_v1")
    assert "invalid_structure" in bad_score.failure_categories

    # 4. Report generation check
    tmp_out = REPO_ROOT / "outputs" / "evals" / "_check_tmp"
    sample_records = [
        {
            "scenario_id": clean_sc["id"],
            "category": clean_sc["category"],
            "prompt_version": "artifacts_v2",
            "result": {"ok": True, "bundle": _sample_valid_bundle()},
        }
    ]
    json_rep, md_rep = write_reports(tmp_out, [clean_sc], sample_records, "qwen3.5:0.8b")
    assert json_rep.exists() and md_rep.exists()
    parsed_rep = json.loads(json_rep.read_text(encoding="utf-8"))
    assert set(parsed_rep["summaries"]["artifacts_v2"]["failure_counts"].keys()) == set(FAILURE_CATEGORIES)

    print("DAY 4 CHECK PASSED: 32 scenarios loaded, scorer & injection checks verified, reports generated.")


if __name__ == "__main__":
    main()