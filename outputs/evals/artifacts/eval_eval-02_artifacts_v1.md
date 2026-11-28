# Engineering Artifacts — Run `eval_eval-02_artifacts_v1`

- **Created (UTC):** 2026-11-27T15:36:30.726964+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Project members upload a CSV or XLSX file to bulk-create tasks after previewing valid and invalid rows.

## User Stories (PM)
### US-1 (`run_id: eval_eval-02_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Upload a CSV or XLSX file to bulk-create tasks after previewing valid and invalid rows.
- **Benefit:** Enables project members to batch create tasks with validation before committing data.
- **Acceptance Criteria:**
  - File upload triggers bulk task creation
  - Preview table highlights valid and invalid rows
  - Upload size is enforced by backend

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User uploads a CSV file to bulk-create tasks (`run_id: eval_eval-02_artifacts_v1`)
- **Given:** Unauthenticated user attempting upload
- **When:** User selects 'Upload' and files a CSV or XLSX, then clicks 'Preview Rows'
- **Then:** Backend validates file size and returns preview table with highlighted valid/invalid rows

### AC-2: User uploads a large XLSX file to bulk-create tasks (`run_id: eval_eval-02_artifacts_v1`)
- **Given:** Unauthenticated user attempting upload
- **When:** User selects 'Upload' and files an XLSX, then clicks 'Preview Rows'
- **Then:** Backend validates file size (max enforced) and returns preview table with highlighted valid/invalid rows

## Implementation Plan (Developer — `run_id: eval_eval-02_artifacts_v1`)
### Frontend
- File Dropzone component
- Preview Table component

### Backend
- CSV/XLSX validation logic
- Bulk task creation API
- Preview table rendering service

### Data
- Uploaded file content
- Validated row list
- Highlighted valid/invalid rows

### APIs
- File upload endpoint
- Bulk task creation API
- Preview table query endpoint

### Dependencies
- Assumed file size enforcement
- Unauthenticated user flow

### Risks
- Large file handling overhead
- Validation logic complexity

## QA Test Cases
### QA-1 [positive]: Upload CSV file triggers bulk task creation (`run_id: eval_eval-02_artifacts_v1`)
- **Steps:**
  1. User selects 'Upload' and files a CSV
  2. User clicks 'Preview Rows'
  3. Backend returns preview table with highlighted valid/invalid rows
- **Expected Result:** Backend validates file size and returns preview table with highlighted valid/invalid rows

### QA-2 [positive]: Upload XLSX file triggers bulk task creation (`run_id: eval_eval-02_artifacts_v1`)
- **Steps:**
  1. User selects 'Upload' and files an XLSX
  2. User clicks 'Preview Rows'
  3. Backend returns preview table with highlighted valid/invalid rows
- **Expected Result:** Backend validates file size (max enforced) and returns preview table with highlighted valid/invalid rows

### QA-3 [negative]: Upload file exceeds size limit triggers error (`run_id: eval_eval-02_artifacts_v1`)
- **Steps:**
  1. User selects 'Upload' and files a CSV or XLSX larger than allowed
  2. Backend rejects upload with clear error message
- **Expected Result:** Backend rejects upload with clear error message indicating size exceeded

## Context-Rich Developer Prompt
Build frontend UI for File Dropzone and Preview Table to handle CSV/XLSX uploads. Implement backend logic to validate file sizes against assumed maximum, return preview table highlighting valid/invalid rows before saving. Ensure unauthenticated user flow is supported.

## Client Progress Update
Requirement specification: Project members upload a CSV or XLSX file to bulk-create tasks after previewing valid and invalid rows. Scope includes UI for Dropzone and Preview Table, backend validation logic, and unauthenticated user flow. Open questions: Required column headers and error download format are unspecified.

## Release Notes
Release v1.0 planned: Implements File Dropzone and Preview Table UI components. Backend will enforce file size limits and return preview table with highlighted valid/invalid rows. Unauthenticated user flow is supported. Error handling for oversized files is specified but not yet deployed.
