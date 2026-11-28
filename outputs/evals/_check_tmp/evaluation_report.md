# DevFlow Copilot — Day 4 Evaluation Report

- **Model:** `qwen3.5:0.8b`
- **Scenarios in Suite:** 1
- **Completed Eval Runs:** 1

## Prompt Version Comparison

| Prompt Version | Runs | Schema OK % | Pass % | Avg Score | Completeness | Fidelity | Testability | Usefulness |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `artifacts_v2` | 1 | 100.0% | 100.0% | 100.0 | 1.0 | 1.0 | 1.0 | 1.0 |

## Failure Category Counts

### `artifacts_v2`
- **hallucination:** 0
- **missing_requirement:** 0
- **invalid_structure:** 0
- **weak_testability:** 0
- **poor_technical_usefulness:** 0
- **injection_vulnerability:** 0

## Known Limitations
- Local small-model (`qwen3.5:0.8b`) latency on CPU makes full 2-version sweeps slow; use `--limit` or checkpoint resume for incremental runs.
- Heuristic scoring checks structural/grounding/safety signals deterministically; subtle domain logic edge cases may still benefit from human spot-checks.
- Unstructured multimodal images in real usage depend on upstream Day 2 extraction accuracy.
