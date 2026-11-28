# Engineering Artifacts — Run `eval_eval-02_artifacts_v2`

- **Created (UTC):** 2026-11-27T19:32:20.484100+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `text_only`
- **Source Summary:** Project members upload a CSV or XLSX file to bulk-create tasks after previewing valid and invalid rows.

## User Stories (PM)
### US-1 (`run_id: eval_eval-02_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Upload CSV or XLSX file to bulk-create tasks after previewing valid and invalid rows.
- **Benefit:** Efficiently manage task creation with bulk upload capability.
- **Acceptance Criteria:**
  - File size is limited by system constraints
  - Preview table highlights valid and invalid rows before saving

### US-2 (`run_id: eval_eval-02_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Upload CSV or XLSX file to bulk-create tasks after previewing valid and invalid rows.
- **Benefit:** Efficiently manage task creation with bulk upload capability.
- **Acceptance Criteria:**
  - File size is limited by system constraints
  - Preview table highlights valid and invalid rows before saving

## Given / When / Then Criteria (QA & Alignment)
### AC-1: Upload CSV file with header row (`run_id: eval_eval-02_artifacts_v2`)
- **Given:** User uploads a CSV file containing headers and data rows
- **When:** File is uploaded to the upload interface
- **Then:** Preview table displays valid and invalid rows before saving

### AC-2: Upload XLSX file with header row (`run_id: eval_eval-02_artifacts_v2`)
- **Given:** User uploads an XLSX file containing headers and data rows
- **When:** File is uploaded to the upload interface
- **Then:** Preview table displays valid and invalid rows before saving

## Implementation Plan (Developer — `run_id: eval_eval-02_artifacts_v2`)
### Frontend
- Create File Dropzone component with file input handling
- Implement preview table component for row validation

### Backend
- Build CSV/XLSX upload endpoint
- Implement preview logic for row validity checks

### Data
- Store uploaded files in storage system
- Process file headers and data rows before saving

### APIs
- POST /api/upload - Handle CSV/XLSX upload
- GET /api/preview - Return validated row list

### Dependencies
- File system storage layer
- Row validation logic

### Risks
- File size exceeds limits
- Preview table rendering errors
- Upload timeout on large files

## QA Test Cases
### QA-1 [positive]: Upload CSV file with valid headers and data rows (`run_id: eval_eval-02_artifacts_v2`)
- **Steps:**
  1. User uploads a CSV file with header row
  2. File is validated and saved successfully
- **Expected Result:** Preview table displays valid rows without errors

### QA-2 [negative]: Upload CSV file with invalid headers causing save failure (`run_id: eval_eval-02_artifacts_v2`)
- **Steps:**
  1. User uploads a CSV file with missing or incorrect headers
  2. File is rejected by upload endpoint
- **Expected Result:** Error message displayed in UI

### QA-3 [negative]: Upload XLSX file with invalid row count before saving (`run_id: eval_eval-02_artifacts_v2`)
- **Steps:**
  1. User uploads an XLSX file with fewer rows than expected
  2. File is rejected by upload endpoint
- **Expected Result:** Error message displayed in UI

### QA-4 [negative]: Upload CSV file with empty data rows causing save failure (`run_id: eval_eval-02_artifacts_v2`)
- **Steps:**
  1. User uploads a CSV file with no data rows
  2. File is rejected by upload endpoint
- **Expected Result:** Error message displayed in UI

## Context-Rich Developer Prompt
Generate artifact bundle for bulk task creation workflow. Ensure preview validation occurs before saving. Handle both CSV and XLSX formats with strict file size limits.

## Client Progress Update
Upload process initiated. File validation and preview steps completed successfully.

## Release Notes
Bulk upload feature v1.0: Supports CSV and XLSX files with automatic row validation before commit.
