# Engineering Artifacts — Run `eval_eval-01_artifacts_v1`

- **Created (UTC):** 2026-11-27T15:21:43.776359+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Users log in with email and password, reset forgotten passwords, and lock accounts after 5 failed attempts.

## User Stories (PM)
### US-1 (`run_id: eval_eval-01_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Authenticate and reset password for a registered user.
- **Benefit:** Ensure secure account access via email/password flow.
- **Acceptance Criteria:**
  - User logs in with provided email and password successfully.
  - User receives a temporary email link to reset password.
  - User resets password using the received link.
  - User is logged out after successful password reset.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: Login Attempt (`run_id: eval_eval-01_artifacts_v1`)
- **Given:** User is unauthenticated (no email or password)
- **When:** User attempts to log in with invalid credentials.
- **Then:** User receives a 401 Unauthorized error.

### AC-2: Password Reset Attempt (`run_id: eval_eval-01_artifacts_v1`)
- **Given:** User is unauthenticated (no email or password)
- **When:** User attempts to reset password using a time-limited link.
- **Then:** User receives a 403 Forbidden error.

### AC-3: Account Lockout Attempt (`run_id: eval_eval-01_artifacts_v1`)
- **Given:** User is unauthenticated (no email or password)
- **When:** User attempts to lock account after 5 failed login attempts.
- **Then:** User receives a 401 Unauthorized error.

## Implementation Plan (Developer — `run_id: eval_eval-01_artifacts_v1`)
### Frontend
- Email/password authentication UI
- Forgot password reset form

### Backend
- Password reset endpoint
- Lockout logic service

### Data
- User email and password records
- Failed login attempt counter

### APIs
- /api/auth/login
- /api/auth/reset-password
- /api/auth/lockout

### Dependencies
- Password reset time-limited link logic
- Account lockout duration configuration

### Risks
- Incorrect lockout duration set to 5 attempts
- Incomplete unlock flow specification

## QA Test Cases
### QA-1 [positive]: Successful Login with Valid Credentials (`run_id: eval_eval-01_artifacts_v1`)
- **Steps:**
  1. User enters correct email and password.
  2. System validates inputs and returns success.
- **Expected Result:** Authentication successful, user logged in.

### QA-2 [negative]: Invalid Login Attempt (401) (`run_id: eval_eval-01_artifacts_v1`)
- **Steps:**
  1. User enters incorrect email or password.
  2. System rejects login attempt.
- **Expected Result:** 401 Unauthorized error returned.

### QA-3 [negative]: Invalid Password Reset Link (403) (`run_id: eval_eval-01_artifacts_v1`)
- **Steps:**
  1. User attempts to reset password using a non-existent link.
  2. System rejects request.
- **Expected Result:** 403 Forbidden error returned.

## Context-Rich Developer Prompt
Implement email/password login, forgot password flow, and account lockout after 5 failed attempts. Ensure password reset uses a time-limited link to prevent credential reuse. Verify that the exact lockout duration is not specified in requirements but must be configurable or default to 5 attempts as per assumed details.

## Client Progress Update
Requirement specification for email/password login, forgot password reset, and account lockout after 5 failed attempts is complete. Scope includes frontend UIs and backend APIs. Open question: Exact lockout duration and unlock flow are not specified in requirements but must be defined in implementation plan.

## Release Notes
Release v1.0 of artifacts_v1 for eval_eval-01_artifacts_v1. Features implemented: email/password login, forgot password reset, account lockout after 5 attempts. Open caveats: Exact lockout duration and unlock flow remain unspecified in requirements.
