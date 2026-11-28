# Engineering Artifacts — Run `eval_eval-20_artifacts_v1`

- **Created (UTC):** 2026-11-27T21:06:01.487850+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Implement a forgot-password reset flow.

## User Stories (PM)
### US-1 (`run_id: eval_eval-20_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Reset password after login failure or account suspension
- **Benefit:** Ensures security by preventing unauthorized access to sensitive credentials
- **Acceptance Criteria:**
  - User successfully resets password within 30 seconds of login failure
  - New password is at least 8 characters long and contains uppercase, lowercase, number, or special character
  - Reset link expires after 14 days

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User logs in and fails to reset password (`run_id: eval_eval-20_artifacts_v1`)
- **Given:** User is unauthenticated or logged out
- **When:** User attempts to reset password after login failure
- **Then:** User receives a secure reset link with 30-second expiration

### AC-2: New password is created after reset (`run_id: eval_eval-20_artifacts_v1`)
- **Given:** User has a valid reset link and new password input
- **When:** User submits new password with complexity rules
- **Then:** Password is stored securely in session state

## Implementation Plan (Developer — `run_id: eval_eval-20_artifacts_v1`)
### Frontend
- Create/reset link UI component
- New password input field with complexity validation

### Backend
- API endpoint for reset link generation
- Session state management for new passwords

### Data
- User login failure event data
- Password reset request payload

### APIs
- POST /api/auth/reset-password
- GET /api/auth/reset-links/{id}

### Dependencies
- _None listed_

### Risks
- Token expiration time not enforced
- Single-use enforcement missing
- Password complexity rules absent

## QA Test Cases
### QA-1 [positive]: Successful password reset flow (`run_id: eval_eval-20_artifacts_v1`)
- **Steps:**
  1. User logs in with invalid credentials
  2. User clicks 'Reset Password' link
- **Expected Result:** User receives secure reset link within 30 seconds

### QA-2 [positive]: New password with complexity rules (`run_id: eval_eval-20_artifacts_v1`)
- **Steps:**
  1. User submits new password with uppercase, lowercase, number, or special char
- **Expected Result:** Password is stored securely in session state

### QA-3 [negative]: Reset link not sent or expired (`run_id: eval_eval-20_artifacts_v1`)
- **Steps:**
  1. User attempts to reset password after login failure
- **Expected Result:** User receives no reset link or link expires after 14 days

## Context-Rich Developer Prompt
Implement a forgot-password reset flow for text-only input mode. Ensure the flow enforces single-use token expiration and requires password complexity rules (uppercase, lowercase, number, special character). Validate that new passwords are stored securely in session state after successful submission.

## Client Progress Update
Requirement specification is complete. Scope includes frontend UI component and backend API endpoint for reset link generation. Open questions: Implement single-use token enforcement logic and define password complexity rules in the backend validation layer.

## Release Notes
Release v1.0 of forgot-password reset flow artifacts. Implemented reset link generation and new password creation. Note: Single-use token enforcement and password complexity rules are not yet implemented; these gaps remain for future releases.
