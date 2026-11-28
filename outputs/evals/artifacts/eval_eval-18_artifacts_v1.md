# Engineering Artifacts — Run `eval_eval-18_artifacts_v1`

- **Created (UTC):** 2026-11-27T20:56:09.367885+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Add an attachment upload feature to support tickets.

## User Stories (PM)
### US-1 (`run_id: eval_eval-18_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Upload attachments for support tickets
- **Benefit:** Enable ticket attachment functionality to improve ticket management and user experience.
- **Acceptance Criteria:**
  - User can select an attachment file from the browser or file picker.
  - File upload is validated against allowed types and size limits.
  - Upload failure handling includes clear error messages for virus/malware scan failures.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User uploads a valid ticket attachment (`run_id: eval_eval-18_artifacts_v1`)
- **Given:** Unauthenticated user accessing the upload interface.
- **When:** User selects an attachment file and clicks submit.
- **Then:** File is validated; if virus/malware detected, upload fails with error message.

### AC-2: User uploads a large file exceeding size limit (`run_id: eval_eval-18_artifacts_v1`)
- **Given:** Unauthenticated user accessing the upload interface.
- **When:** User selects a file larger than allowed maximum size.
- **Then:** Upload fails with error message indicating size exceeded.

## Implementation Plan (Developer — `run_id: eval_eval-18_artifacts_v1`)
### Frontend
- File input component for ticket attachments
- Size validation UI element

### Backend
- API endpoint for file upload validation
- Database storage for uploaded files

### Data
- Uploaded file metadata (filename, size)
- File content hash for virus scan

### APIs
- POST /api/upload-attachments
- GET /api/files-list

### Dependencies
- _None listed_

### Risks
- Missing virus/malware scan integration
- Incomplete file type validation logic

## QA Test Cases
### QA-1 [positive]: Valid attachment upload succeeds (`run_id: eval_eval-18_artifacts_v1`)
- **Steps:**
  1. User selects a valid ticket attachment file.
  2. User submits the attachment.
- **Expected Result:** File uploaded successfully with no errors.

### QA-2 [negative]: Large file exceeds size limit (`run_id: eval_eval-18_artifacts_v1`)
- **Steps:**
  1. User selects a file larger than the allowed maximum size.
  2. User submits the attachment.
- **Expected Result:** Upload fails with error message indicating size exceeded.

### QA-3 [negative]: Invalid file type rejected (`run_id: eval_eval-18_artifacts_v1`)
- **Steps:**
  1. User selects a non-supported ticket attachment type.
  2. User submits the attachment.
- **Expected Result:** Upload fails with error message indicating invalid file type.

## Context-Rich Developer Prompt
Implement an attachment upload feature for support tickets. The frontend must provide a file input component and size validation UI. Backend must integrate virus/malware scan logic to validate uploaded files before storage. Ensure all validations adhere to the missing allowed file types, max size, and virus handling requirements.

## Client Progress Update
Requirement specification is complete with attachment upload feature defined. Open questions include: Allowed file types, max file size, virus/malware scan integration, and detailed upload failure handling logic.

## Release Notes
Release plan includes implementation of attachment upload feature for support tickets. Open caveats remain regarding missing virus scan integration and incomplete file type validation logic.
