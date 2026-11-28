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

## Day 2: Multimodal Requirements Analysis (`multimodal_v1`)

### Overview
Added local-first multimodal requirement normalization supporting **`text_only`**, **`image_only`**, and **`combined`** (text + image) inputs using `qwen3.5:0.8b` via local Ollama (`http://localhost:11434/api/chat`), built with Python standard library modules (`urllib.request`, `base64`, `json`, `pathlib`) and Pydantic schema validation.

### Key Files
- `schemas/multimodal.py`: Defines `UIEvidenceItem`, `NormalizedRequirementContext`, and `MultimodalAnalysisResult`, plus `@field_validator(..., mode="before")` coercion from single strings to `list[str]` for list fields (`observed_facts`, `assumed_details`, `absent_or_unclear`, and `interactions`).
- `prompts/multimodal_v1.py`: Defines `PROMPT_VERSION = "multimodal_v1"`, system instructions separating observed facts, assumptions, missing/unclear items, and UI elements, and `build_multimodal_prompt(...)`.
- `services/multimodal_analyzer.py`: Handles input guardrails, base64 image encoding, non-streaming JSON requests (`"think": False`, `"format": "json"`), error handling, latency tracking, and Pydantic validation.
- `tests/run_day2_batch.py`: Runs 15 test cases (5 text-only, 5 image-only, 5 combined) plus a missing-image failure test (`fail_missing_image`), saving results to JSON.

### Day 2 Batch Test Summary (`tests/day2_results_2.json`)
- **Schema pass rate:** **14/15** non-error cases returned valid `NormalizedRequirementContext` objects (`ok: true`), and `fail_missing_image` returned `ok: false` in `0.0s` without hitting Ollama.
- **Observed notes & limitations:**
  - Single-string `absent_or_unclear` outputs from `qwen3.5:0.8b` were normalized into single-item lists via Pydantic `@field_validator`.
  - One combined run (`comb_05_error`) hit a transient Ollama `HTTP 500` error during back-to-back local runs, and inference latency generally ranged between ~18s and ~37s (with one outlier at ~94s).
  - Synthetic solid-color PNG fixtures lack visible UI widgets/text, and `input_mode` can occasionally be mislabeled inside model JSON unless set deterministically in code.

  ## Day 3: Engineering Artifact Generator

Transforms a `NormalizedRequirementContext` into structured PM, Developer, and QA artifacts (`run_metadata`, `user_stories`, `given_when_then`, `implementation_plan`, `qa_test_cases`, `developer_prompt`, `client_progress_update`, and `release_notes`) using `qwen3.5:0.8b` via Ollama, Pydantic validation/coercion, and dual `.json` + `.md` exports tagged by `run_id`.

### Key Files
- `schemas/artifacts.py`: Pydantic models, `run_id` lineage fields, and type coercion validators (`_coerce_list_of_str`, `_coerce_str`).
- `prompts/artifacts_v1.py`: Versioned system/user prompts (`artifacts_v1`) enforcing grounding, concise output, and non-empty risks/dependencies.
- `services/artifact_generator.py`: Ollama client call, JSON parsing/validation, error handling, and `.json`/`.md` artifact exporters.
- `tests/run_day3_check.py`: Automated verification script for happy-path generation, lineage checks, exports, and input guards.

### Run Verification
```powershell
python tests/run_day3_check.py
