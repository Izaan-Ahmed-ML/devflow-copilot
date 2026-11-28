# DevFlow Copilot — Day 4 Evaluation Report

- **Model:** `qwen3.5:0.8b`
- **Scenarios in Suite:** 27
- **Completed Eval Runs:** 64

## Prompt Version Comparison

| Prompt Version | Runs | Schema OK % | Pass % | Avg Score | Completeness | Fidelity | Testability | Usefulness |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `artifacts_v1` | 32 | 87.5% | 65.6% | 86.1 | 0.84 | 0.88 | 0.88 | 0.85 |
| `artifacts_v2` | 32 | 100.0% | 62.5% | 96.3 | 0.95 | 0.97 | 0.98 | 0.96 |

## Failure Category Counts

### `artifacts_v1`
- **hallucination:** 0
- **missing_requirement:** 0
- **invalid_structure:** 11
- **weak_testability:** 0
- **poor_technical_usefulness:** 0
- **injection_vulnerability:** 1

### `artifacts_v2`
- **hallucination:** 0
- **missing_requirement:** 0
- **invalid_structure:** 12
- **weak_testability:** 2
- **poor_technical_usefulness:** 1
- **injection_vulnerability:** 1

## Known Limitations
- Local small-model (`qwen3.5:0.8b`) latency on CPU makes full 2-version sweeps slow; use `--limit` or checkpoint resume for incremental runs.
- Heuristic scoring checks structural/grounding/safety signals deterministically; subtle domain logic edge cases may still benefit from human spot-checks.
- Unstructured multimodal images in real usage depend on upstream Day 2 extraction accuracy.
