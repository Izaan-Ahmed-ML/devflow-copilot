import json
from typing import Any, Dict, List

from schemas.artifacts import GenerationRunMetadata
from schemas.multimodal import NormalizedRequirementContext

PROMPT_VERSION = "artifacts_v1"

SYSTEM_PROMPT = """You are DevFlow Copilot's Engineering Artifact Generator.
Convert a NormalizedRequirementContext into engineering artifacts for PM, Developer, and QA, plus a developer prompt, client progress update, and release notes.

Strict Rules:
1. Ground every artifact in the provided NormalizedRequirementContext (summary, observed_facts, assumed_details, absent_or_unclear, ui_elements). Do not invent facts as confirmed.
2. Treat this run as requirement-to-artifact planning/specification—NEVER claim features or code are already implemented or deployed. Frame deliverables as planned, specified, or proposed.
3. Never use placeholders like "<role>" or "TBD" when a concrete role or item can be inferred from context (e.g., "End User" or "Registered User").
4. Every user story, Given/When/Then criterion, and QA test case must cover a distinct scenario or edge case—do not repeat identical scenarios or write contradictory counts (e.g., never tie a 4-attempt lockout to 5 failed attempts).
5. Always populate implementation_plan.dependencies and implementation_plan.risks using assumed_details and absent_or_unclear items.
6. Keep wording concise (roughly 8–15 words per item) and lists short (at most 2–3 items per list) so JSON generation completes cleanly.
7. Output strictly valid JSON matching the requested schema—no markdown fences, no extra commentary outside JSON.
"""


def _format_context_payload(context: NormalizedRequirementContext) -> str:
    payload: Dict[str, Any] = {
        "input_mode": context.input_mode,
        "summary": context.summary,
        "observed_facts": context.observed_facts,
        "assumed_details": context.assumed_details,
        "absent_or_unclear": context.absent_or_unclear,
        "ui_elements": [item.model_dump() for item in context.ui_elements],
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)


def build_artifacts_prompt(
    context: NormalizedRequirementContext,
    run_meta: GenerationRunMetadata,
    max_stories: int = 1,
    max_gwt: int = 2,
    max_qa_cases: int = 3,
) -> List[Dict[str, str]]:
    context_json = _format_context_payload(context)

    user_prompt = f"""Generate engineering artifacts for run_id "{run_meta.run_id}" from this NormalizedRequirementContext:

{context_json}

Return a single JSON object with these exact top-level keys:
- "run_metadata": {{
    "run_id": "{run_meta.run_id}",
    "created_at_utc": "{run_meta.created_at_utc}",
    "model_name": "{run_meta.model_name}",
    "prompt_version": "{run_meta.prompt_version}",
    "source_input_mode": "{run_meta.source_input_mode}",
    "source_summary": {json.dumps(run_meta.source_summary, ensure_ascii=False)}
  }}
- "user_stories": list of at most {max_stories} object(s), each with:
    "run_id" ("{run_meta.run_id}"), "story_id" ("US-1", ...),
    "role" (concrete role string, e.g., "Registered User"),
    "goal" (what they want to do),
    "benefit" (why it matters based on context),
    "acceptance_criteria" (list of 2–3 short strings)
- "given_when_then": list of at most {max_gwt} distinct object(s), each with:
    "run_id" ("{run_meta.run_id}"), "criterion_id" ("AC-1", ...),
    "scenario" (short distinct title),
    "given" (precondition consistent with flow, e.g., unauthenticated user for login/reset),
    "when" (specific action or count),
    "then" (expected outcome consistent with the exact count/action)
- "implementation_plan": object with:
    "run_id" ("{run_meta.run_id}"),
    "frontend" (list of 1–2 short strings),
    "backend" (list of 1–2 short strings),
    "data" (list of 1–2 short strings),
    "apis" (list of 1–2 short strings),
    "dependencies" (list of 1–2 strings from assumptions/context),
    "risks" (list of 1–2 strings from absent_or_unclear/assumptions)
- "qa_test_cases": list of at most {max_qa_cases} distinct object(s) mixing "positive" and "negative" categories, each with:
    "run_id" ("{run_meta.run_id}"), "case_id" ("QA-1", ...),
    "category" ("positive" or "negative"),
    "title" (short distinct title),
    "steps" (list of 1–2 short step strings matching exact counts/inputs),
    "expected_result" (concise string matching the steps)
- "developer_prompt": string (concise implementation brief referencing facts, assumptions, and open gaps)
- "client_progress_update": string (concise status of requirement specification, planned scope, and open questions—not code completion)
- "release_notes": string (concise planned/draft release summary and open caveats/unknowns)
"""

    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]