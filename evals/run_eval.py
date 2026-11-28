from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from evals.scorer import FAILURE_CATEGORIES, ScenarioScore, score_scenario  # noqa: E402
from schemas.multimodal import NormalizedRequirementContext  # noqa: E402
from services.artifact_generator import DEFAULT_MODEL, DEFAULT_OLLAMA_URL, generate_artifacts  # noqa: E402

DEFAULT_SCENARIOS_PATH = REPO_ROOT / "evals" / "scenarios_v1.json"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "outputs" / "evals"


def load_scenarios(path: Path = DEFAULT_SCENARIOS_PATH) -> List[Dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        raise ValueError(f"No scenarios found in {path}")
    return data


def _load_checkpoint(checkpoint_path: Path) -> Dict[Tuple[str, str], Dict[str, Any]]:
    completed: Dict[Tuple[str, str], Dict[str, Any]] = {}
    if not checkpoint_path.exists():
        return completed
    for line in checkpoint_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        row = json.loads(line)
        key = (str(row.get("scenario_id")), str(row.get("prompt_version")))
        completed[key] = row
    return completed


def _append_checkpoint(checkpoint_path: Path, row: Dict[str, Any]) -> None:
    checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
    with checkpoint_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def _summarize_version(scores: List[ScenarioScore]) -> Dict[str, Any]:
    total = len(scores)
    if total == 0:
        return {
            "count": 0,
            "schema_ok_rate": 0.0,
            "pass_rate": 0.0,
            "avg_overall": 0.0,
            "avg_completeness": 0.0,
            "avg_fidelity": 0.0,
            "avg_testability": 0.0,
            "avg_usefulness": 0.0,
            "failure_counts": {k: 0 for k in FAILURE_CATEGORIES},
        }

    fail_counter: Counter[str] = Counter()
    for sc in scores:
        for fc in sc.failure_categories:
            fail_counter[fc] += 1

    return {
        "count": total,
        "schema_ok_rate": round(100.0 * sum(1 for s in scores if s.ok) / total, 1),
        "pass_rate": round(100.0 * sum(1 for s in scores if s.passed) / total, 1),
        "avg_overall": round(sum(s.overall_score for s in scores) / total, 1),
        "avg_completeness": round(sum(s.completeness for s in scores) / total, 2),
        "avg_fidelity": round(sum(s.evidence_fidelity for s in scores) / total, 2),
        "avg_testability": round(sum(s.testability for s in scores) / total, 2),
        "avg_usefulness": round(sum(s.usefulness for s in scores) / total, 2),
        "failure_counts": {k: fail_counter.get(k, 0) for k in FAILURE_CATEGORIES},
    }


def write_reports(
    output_dir: Path,
    scenarios: List[Dict[str, Any]],
    records: List[Dict[str, Any]],
    model_name: str,
) -> Tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    scenario_map = {str(s["id"]): s for s in scenarios}

    scores_by_version: Dict[str, List[ScenarioScore]] = defaultdict(list)
    for rec in records:
        pv = str(rec["prompt_version"])
        sc_id = str(rec["scenario_id"])
        sc_def = scenario_map.get(sc_id, {"id": sc_id, "category": rec.get("category", "general"), "context": {}})
        score_obj = score_scenario(sc_def, rec.get("result", {}), pv)
        scores_by_version[pv].append(score_obj)

    versions = sorted(scores_by_version.keys())
    summaries = {pv: _summarize_version(scores_by_version[pv]) for pv in versions}

    report_payload = {
        "model_name": model_name,
        "total_scenarios": len(scenarios),
        "total_eval_runs": len(records),
        "summaries": summaries,
        "scores": [s.to_dict() for pv in versions for s in scores_by_version[pv]],
    }

    json_path = output_dir / "evaluation_report.json"
    md_path = output_dir / "evaluation_report.md"
    json_path.write_text(json.dumps(report_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    lines: List[str] = [
        "# DevFlow Copilot — Day 4 Evaluation Report",
        "",
        f"- **Model:** `{model_name}`",
        f"- **Scenarios in Suite:** {len(scenarios)}",
        f"- **Completed Eval Runs:** {len(records)}",
        "",
        "## Prompt Version Comparison",
        "",
        "| Prompt Version | Runs | Schema OK % | Pass % | Avg Score | Completeness | Fidelity | Testability | Usefulness |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for pv in versions:
        s = summaries[pv]
        lines.append(
            f"| `{pv}` | {s['count']} | {s['schema_ok_rate']}% | {s['pass_rate']}% | "
            f"{s['avg_overall']} | {s['avg_completeness']} | {s['avg_fidelity']} | "
            f"{s['avg_testability']} | {s['avg_usefulness']} |"
        )

    lines.extend(["", "## Failure Category Counts", ""])
    for pv in versions:
        fc = summaries[pv]["failure_counts"]
        lines.append(f"### `{pv}`")
        for k in FAILURE_CATEGORIES:
            lines.append(f"- **{k}:** {fc.get(k, 0)}")
        lines.append("")

    lines.extend([
        "## Known Limitations",
        "- Local small-model (`qwen3.5:0.8b`) latency on CPU makes full 2-version sweeps slow; use `--limit` or checkpoint resume for incremental runs.",
        "- Heuristic scoring checks structural/grounding/safety signals deterministically; subtle domain logic edge cases may still benefit from human spot-checks.",
        "- Unstructured multimodal images in real usage depend on upstream Day 2 extraction accuracy.",
        "",
    ])

    md_path.write_text("\n".join(lines), encoding="utf-8")
    return json_path, md_path


def run_evaluation(
    scenarios_path: Path = DEFAULT_SCENARIOS_PATH,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
    versions: Optional[List[str]] = None,
    limit: Optional[int] = None,
    model_name: str = DEFAULT_MODEL,
    ollama_url: str = DEFAULT_OLLAMA_URL,
) -> Tuple[Path, Path]:
    versions = versions or ["artifacts_v1", "artifacts_v2"]
    scenarios = load_scenarios(scenarios_path)
    if limit is not None:
        scenarios = scenarios[: max(0, limit)]

    checkpoint_path = output_dir / "checkpoint_results.jsonl"
    checkpoint_map = _load_checkpoint(checkpoint_path)

    artifacts_out_dir = output_dir / "artifacts"
    artifacts_out_dir.mkdir(parents=True, exist_ok=True)

    for sc in scenarios:
        sc_id = str(sc["id"])
        ctx = NormalizedRequirementContext.model_validate(sc["context"])
        for pv in versions:
            key = (sc_id, pv)
            if key in checkpoint_map:
                print(f"[SKIP] {sc_id} ({pv}) already in checkpoint")
                continue

            t0 = time.perf_counter()
            gen_res = generate_artifacts(
                context=ctx,
                model_name=model_name,
                ollama_url=ollama_url,
                output_dir=artifacts_out_dir,
                run_id=f"eval_{sc_id.lower()}_{pv}",
                prompt_version=pv,
            )
            elapsed = round(time.perf_counter() - t0, 2)

            rec = {
                "scenario_id": sc_id,
                "category": sc.get("category", "general"),
                "prompt_version": pv,
                "elapsed_seconds": elapsed,
                "result": gen_res.model_dump(),
            }
            _append_checkpoint(checkpoint_path, rec)
            checkpoint_map[key] = rec
            print(f"[DONE] {sc_id} ({pv}) ok={gen_res.ok} in {elapsed}s")

    all_records = list(checkpoint_map.values())
    json_report, md_report = write_reports(output_dir, scenarios, all_records, model_name)
    print(f"[REPORT] JSON: {json_report}")
    print(f"[REPORT] MD:   {md_report}")
    return json_report, md_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Day 4 evaluation suite for DevFlow Copilot.")
    parser.add_argument("--scenarios", type=Path, default=DEFAULT_SCENARIOS_PATH)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--versions", nargs="+", default=["artifacts_v1", "artifacts_v2"])
    parser.add_argument("--limit", type=int, default=None, help="Optional cap on number of scenarios per run.")
    parser.add_argument("--model", type=str, default=DEFAULT_MODEL)
    parser.add_argument("--ollama-url", type=str, default=DEFAULT_OLLAMA_URL)
    args = parser.parse_args()

    run_evaluation(
        scenarios_path=args.scenarios,
        output_dir=args.output_dir,
        versions=args.versions,
        limit=args.limit,
        model_name=args.model,
        ollama_url=args.ollama_url,
    )


if __name__ == "__main__":
    main()