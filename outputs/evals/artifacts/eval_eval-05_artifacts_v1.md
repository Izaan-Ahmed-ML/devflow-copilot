# Engineering Artifacts — Run `eval_eval-05_artifacts_v1`

- **Created (UTC):** 2026-11-27T19:50:12.666957+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Users can save filter combinations and sort preferences as named presets for quick reuse.

## User Stories (PM)
### US-1 (`run_id: eval_eval-05_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Save filter and sort combinations as named presets for quick reuse.
- **Benefit:** Enables rapid configuration of issue filtering and sorting preferences without manual entry.
- **Acceptance Criteria:**
  - Users can select a preset from the Preset Selector UI.
  - The selected preset filters the issue list based on saved criteria.
  - Sorting preferences are applied to the filtered results.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User selects a custom preset for filtering. (`run_id: eval_eval-05_artifacts_v1`)
- **Given:** User is logged in as Registered User and has no active authentication session.
- **When:** User clicks the Preset Selector to view saved filters and sort preferences.
- **Then:** User sees a list of available presets with their associated filter criteria and sorting options.

### AC-2: User selects a preset to apply filtering. (`run_id: eval_eval-05_artifacts_v1`)
- **Given:** User is logged in as Registered User with an active authentication session.
- **When:** User clicks the Preset Selector and chooses a saved preset from the list.
- **Then:** The system applies the selected preset's filter criteria to the current issue list, updating the filtered results.

## Implementation Plan (Developer — `run_id: eval_eval-05_artifacts_v1`)
### Frontend
- Preset Selector component with dropdown and save button.
- Preset List component displaying saved filters and sort options.

### Backend
- API endpoint to retrieve saved presets by user ID.
- API endpoint to apply filter criteria based on preset selection.

### Data
- Saved filter combinations per user account.
- Current issue list for filtering results.

### APIs
- /api/users/{user_id}/presets
- /api/issues/{issue_id}/apply_filter

### Dependencies
- User authentication state (logged in/unauthenticated)
- Saved preset data storage

### Risks
- Maximum number of saved presets is unspecified.
- Presets may conflict with existing filter logic.

## QA Test Cases
### QA-1 [positive]: User selects a preset and filters the issue list. (`run_id: eval_eval-05_artifacts_v1`)
- **Steps:**
  1. User logs in as Registered User.
  2. User clicks Preset Selector to view saved presets.
- **Expected Result:** User sees a list of available presets with their associated filter criteria and sorting options.

### QA-2 [positive]: User applies a preset to the issue list. (`run_id: eval_eval-05_artifacts_v1`)
- **Steps:**
  1. User logs in as Registered User with an active session.
  2. User selects a saved preset from the Preset Selector.
- **Expected Result:** The system applies the selected preset's filter criteria to the current issue list, updating results.

### QA-3 [negative]: User selects a non-existent preset. (`run_id: eval_eval-05_artifacts_v1`)
- **Steps:**
  1. User logs in as Registered User.
  2. User clicks Preset Selector and tries to select a preset that does not exist.
- **Expected Result:** No error occurs; the system ignores invalid selections or displays a generic message if implemented.

## Context-Rich Developer Prompt
Generate frontend UI for Preset Selector component with dropdown and save button. Implement backend API to retrieve saved presets by user ID and apply filter criteria based on preset selection. Ensure data storage handles maximum preset count safely without exceeding limits.

## Client Progress Update
Requirement specification is complete. Scope includes saving filter combinations and sort preferences as named presets for quick reuse. Open questions: Define maximum number of saved presets to prevent infinite loops or performance issues.

## Release Notes
Release v1.0 artifacts_v1: Users can now save filter combinations and sort preferences as named presets for quick reuse. Implementation plan includes frontend UI, backend APIs, data storage, and QA testing. Open caveats: Maximum preset count is unspecified; ensure robustness against invalid selections.
