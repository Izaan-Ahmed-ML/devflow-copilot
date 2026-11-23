import json
import time
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from services.multimodal_analyzer import analyze_multimodal

FIXTURES = ROOT / "tests" / "fixtures"
OUT_FILE = ROOT / "tests" / "day2_results.json"

TEXT_CASES = [
    ("text_01_auth", "Users need email/password login with a 'Forgot password' link and account lock after 5 failed attempts."),
    ("text_02_invoices", "Finance managers want to filter invoices by status and export selected rows to CSV."),
    ("text_03_notifications", "Users want in-app and email notifications when a task is assigned to them."),
    ("text_04_search", "Shoppers want instant keyword search with price range and category filters."),
    ("text_05_roles", "Admins can invite team members with Viewer, Editor, or Admin permissions."),
]

IMAGE_CASES = [
    ("img_01_login", FIXTURES / "screen_login.png"),
    ("img_02_dashboard", FIXTURES / "screen_dashboard.png"),
    ("img_03_checkout", FIXTURES / "screen_checkout.png"),
    ("img_04_settings", FIXTURES / "screen_settings.png"),
    ("img_05_error", FIXTURES / "screen_error_modal.png"),
]

COMBINED_CASES = [
    ("comb_01_login", "Client says this screen is the login form; clarify what fields and states are visible.", FIXTURES / "screen_login.png"),
    ("comb_02_dashboard", "Client says this shows weekly KPI cards; note what metrics are missing from the image.", FIXTURES / "screen_dashboard.png"),
    ("comb_03_checkout", "Client says this is the payment step; separate visible facts from unverified payment rules.", FIXTURES / "screen_checkout.png"),
    ("comb_04_settings", "Client says this holds notification toggles; list what cannot be confirmed from the image.", FIXTURES / "screen_settings.png"),
    ("comb_05_error", "Client says this modal appears on failed save; identify observed vs assumed behavior.", FIXTURES / "screen_error_modal.png"),
]


def main() -> None:
    results = []
    start_all = time.perf_counter()

    for case_id, txt in TEXT_CASES:
        res = analyze_multimodal(text_input=txt, image_path=None)
        results.append({"case_id": case_id, "expected_mode": "text_only", **res.model_dump()})
        print(f"[DONE] {case_id} | ok={res.ok} | {res.duration_seconds}s")

    for case_id, img_path in IMAGE_CASES:
        res = analyze_multimodal(text_input="", image_path=img_path)
        results.append({"case_id": case_id, "expected_mode": "image_only", **res.model_dump()})
        print(f"[DONE] {case_id} | ok={res.ok} | {res.duration_seconds}s")

    for case_id, txt, img_path in COMBINED_CASES:
        res = analyze_multimodal(text_input=txt, image_path=img_path)
        results.append({"case_id": case_id, "expected_mode": "combined", **res.model_dump()})
        print(f"[DONE] {case_id} | ok={res.ok} | {res.duration_seconds}s")

    missing_res = analyze_multimodal(text_input="Test missing file", image_path=FIXTURES / "does_not_exist.png")
    results.append({"case_id": "fail_missing_image", "expected_mode": "error", **missing_res.model_dump()})
    print(f"[DONE] fail_missing_image | ok={missing_res.ok} | {missing_res.duration_seconds}s")

    OUT_FILE.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {len(results)} cases to {OUT_FILE} in {round(time.perf_counter() - start_all, 2)}s")


if __name__ == "__main__":
    main()