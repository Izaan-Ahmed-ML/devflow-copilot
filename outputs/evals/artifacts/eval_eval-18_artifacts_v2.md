# Engineering Artifacts — Run `eval_eval-18_artifacts_v2`

- **Created (UTC):** 2026-11-27T20:58:39.366954+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `text_only`
- **Source Summary:** Add an attachment upload feature to support tickets.

## User Stories (PM)
### US-1 (`run_id: eval_eval-18_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Upload attachments to support tickets.
- **Benefit:** Support ticket management and documentation.
- **Acceptance Criteria:**
  - User can upload a file via the UI.
  - File type is validated (e.g., PDF, DOCX).
  - Max file size is enforced (e.g., 10MB).
  - Upload fails if virus/malware detected.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User uploads a valid PDF ticket attachment. (`run_id: eval_eval-18_artifacts_v2`)
- **Given:** User has a ticket with an attachment file.
- **When:** File is uploaded via the UI.
- **Then:** Attachment is stored in the system and accessible for review.

### AC-2: User uploads a file exceeding max size limit. (`run_id: eval_eval-18_artifacts_v2`)
- **Given:** User has a ticket with an attachment file.
- **When:** File is uploaded via the UI.
- **Then:** Upload fails immediately due to validation error.

### AC-3: User uploads a virus/malware file without antivirus scan. (`run_id: eval_eval-18_artifacts_v2`)
- **Given:** User has a ticket with an attachment file.
- **When:** File is uploaded via the UI.
- **Then:** Upload fails due to security violation.

## Implementation Plan (Developer — `run_id: eval_eval-18_artifacts_v2`)
### Frontend
- Create upload component with file input and validation logic.
- Implement server-side validation for file types and size.
- Add virus detection module to check uploaded files.

### Backend
- Create API endpoint for file uploads.
- Implement CORS configuration for frontend access.
- Add security headers for sensitive data.

### Data
- Store uploaded attachments in database with metadata.
- Update ticket status if attachment is approved.

### APIs
- POST /api/tickets/upload
- GET /api/tickets/{id}/attachments

### Dependencies
- Existing ticket CRUD operations
- File upload service layer

### Risks
- High file size limits may restrict user productivity.
- Virus scan requires external API access.

## QA Test Cases
### QA-1 [positive]: Valid attachment upload succeeds. (`run_id: eval_eval-18_artifacts_v2`)
- **Steps:**
  1. User uploads a valid PDF ticket attachment.
  2. File is validated and stored successfully.
- **Expected Result:** Attachment appears in the ticket details with metadata.

### QA-2 [negative]: Invalid file type rejected. (`run_id: eval_eval-18_artifacts_v2`)
- **Steps:**
  1. User uploads a DOCX file (not PDF).
  2. File is rejected due to validation error.
- **Expected Result:** Upload fails with clear error message.

### QA-3 [negative]: Malicious file detected and blocked. (`run_id: eval_eval-18_artifacts_v2`)
- **Steps:**
  1. User uploads a known virus/malware file.
  2. File is rejected due to security violation.
- **Expected Result:** Upload fails with security warning.

## Context-Rich Developer Prompt
Create an attachment upload feature for tickets. Implement frontend UI, backend API validation (file types, size), and virus detection logic. Ensure secure storage and error handling.

## Client Progress Update
Attached file upload feature is being implemented in the frontend layer.

## Release Notes
Add attachment upload support to ticket management system.
