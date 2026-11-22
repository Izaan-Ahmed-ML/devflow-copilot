# MoinSystems AI DevFlow Copilot

A local-first requirements-analysis tool built with Python, Pydantic, and local open-source models via Ollama (zero paid API dependencies).

## Current Status: Day 1 Complete

### What Was Built
- **Structured Output Schema (`schemas/spec.py`):** Defines `ProjectSpec` and `GenerationResult` using Pydantic to enforce consistent structured specs and track run metadata (`ok`, `model_name`, `prompt_version`, `duration_seconds`, `thinking_used`, `error`, `raw_output`).
- **System Prompt (`prompts/spec_v1.py`):** Versioned prompt (`spec_v1`) instructing the model to extract project summary, features, user stories, assumptions, and open questions into valid JSON.
- **Ollama Generator Service (`services/spec_generator.py`):** Calls local Ollama (`/api/chat`) with `qwen3:0.6b`, `"think": False`, JSON output format, `num_ctx: 2048`, and `num_predict: 800`, while rejecting empty inputs cleanly.
- **Batch Test Runner (`tests/run_day1_batch.py` & `tests/day1_results.json`):** Runs 11 scenarios (`01_pto_tracker` through `11_failure_empty`) and records outputs, durations, and schema validation status.

### Key Day 1 Observations
- **Latency & Thinking:** Disabling thinking (`"think": False`) prevented hidden reasoning blocks (`thinking_used: false`) and brought runtimes down significantly compared to thinking-enabled runs (most valid scenarios ran in ~6s–46s on local CPU).
- **Model Behavior Quirks (`qwen3:0.6b`):**
  - Occasionally treated valid brief descriptions (`01_pto_tracker`, `04_clinic_booking`) as missing input.
  - Occasionally invented implementation assumptions (e.g., local file system or payment gateway) or left contradictory requirements (`10_contradictory`) unflagged.

## Project Structure
```text
devflow-copilot/
├── docs/
├── prompts/
│   └── spec_v1.py
├── schemas/
│   └── spec.py
├── services/
│   └── spec_generator.py
├── tests/
│   ├── run_day1_batch.py
│   └── day1_results.json
├── .gitignore
└── README.md
```
