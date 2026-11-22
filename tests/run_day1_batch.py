import json
from pathlib import Path
from services.spec_generator import generate_spec

SCENARIOS = [
    ("01_pto_tracker", "Internal PTO request app for staff and managers. Budget not mentioned."),
    ("02_crud_notes", "Simple personal note-taking web app with create, edit, delete, and search."),
    ("03_ecommerce_cart", "Online store selling handmade candles with shopping cart and checkout. No payment gateway specified."),
    ("04_clinic_booking", "Appointment booking system for a dental clinic. Time zone and cancellation rules unclear."),
    ("05_crm_leads", "Lightweight CRM for sales reps to track leads, call logs, and deal stages."),
    ("06_saas_dashboard", "Analytics dashboard showing weekly active users and conversion rates."),
    ("07_mobile_expense", "Mobile app to snap receipt photos and submit monthly expense reports."),
    ("08_webhook_sync", "Backend service that receives order webhooks and syncs inventory."),
    ("09_ambiguous_vague", "Build an AI platform that makes workflows smarter and faster for everyone."),
    ("10_contradictory", "Mobile app must work 100% offline with zero local storage and sync live every second."),
    ("11_failure_empty", "   "),
]


def main() -> None:
    results = []
    for name, prompt_text in SCENARIOS:
        res = generate_spec(prompt_text)
        status = "PASS" if (name != "11_failure_empty" and res.ok) or (name == "11_failure_empty" and not res.ok) else "UNEXPECTED"
        print(f"[{status}] {name} | ok={res.ok} | time={res.duration_seconds}s | err={res.error or 'none'}")
        results.append({
            "scenario": name,
            "expected_behavior": "reject_empty" if name == "11_failure_empty" else "valid_spec",
            "result": res.model_dump(),
        })

    out_path = Path("tests/day1_results.json")
    out_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\nSaved {len(results)} results to {out_path}")


if __name__ == "__main__":
    main()