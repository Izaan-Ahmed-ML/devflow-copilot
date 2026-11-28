# Engineering Artifacts — Run `eval_eval-05_artifacts_v2`

- **Created (UTC):** 2026-11-27T19:52:34.176891+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `text_only`
- **Source Summary:** Users can save filter combinations and sort preferences as named presets for quick reuse.

## User Stories (PM)
### US-1 (`run_id: eval_eval-05_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Select preset filters to filter the issue list.
- **Benefit:** Save and reuse filter combinations for quick access.
- **Acceptance Criteria:**
  - Preset selector displays available presets.
  - User can select a preset from the dropdown.
  - Selected preset filters the issue list correctly.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: Selecting a preset filter (`run_id: eval_eval-05_artifacts_v2`)
- **Given:** User is logged in and has access to the system.
- **When:** User selects a preset from the Preset Selector UI element.
- **Then:** The issue list is filtered according to the selected preset's criteria.

## Implementation Plan (Developer — `run_id: eval_eval-05_artifacts_v2`)
### Frontend
- Implement Preset Selector component with dropdown and save button.
- Add event listeners for preset selection to update filters.

### Backend
- Create API endpoint to fetch saved presets by user ID.
- Implement filter logic using the selected preset's criteria.

### Data
- Store saved presets in database with user context.

### APIs
- POST /api/presets
- GET /api/presets/:user_id

### Dependencies
- User authentication service
- Filter logic service

### Risks
- Preset name collisions with existing UI elements.
- Performance impact of loading all presets on every filter.

## QA Test Cases
### QA-1 [positive]: Valid preset selection returns correct results (`run_id: eval_eval-05_artifacts_v2`)
- **Steps:**
  1. User selects a valid preset from the UI.
  2. Filtering action is executed on the issue list.
- **Expected Result:** Issue list is filtered according to the selected preset's criteria.

### QA-2 [negative]: Invalid or unauthorized input fails validation (`run_id: eval_eval-05_artifacts_v2`)
- **Steps:**
  1. User selects a preset with invalid criteria.
  2. Filtering action is executed on the issue list.
- **Expected Result:** No filtering occurs, or error message indicates invalid input.

### QA-3 [negative]: Reset functionality without new password fails (`run_id: eval_eval-05_artifacts_v2`)
- **Steps:**
  1. User clicks a reset link.
  2. New password is not set immediately.
- **Expected Result:** No password reset occurs, or error indicates missing credentials.

## Context-Rich Developer Prompt
Create Preset Selector UI component with dropdown for user selection and save button. Implement backend API to fetch saved presets by user ID and filter the issue list based on selected preset criteria.

## Client Progress Update
Implementing Preset Selector UI and filtering logic is in progress.

## Release Notes
Presets feature will be available for registered users with a custom name, allowing quick reuse of filter combinations.
