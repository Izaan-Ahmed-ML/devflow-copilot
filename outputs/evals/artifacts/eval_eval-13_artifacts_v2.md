# Engineering Artifacts — Run `eval_eval-13_artifacts_v2`

- **Created (UTC):** 2026-11-27T20:32:14.882025+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `text_only`
- **Source Summary:** Lock user accounts immediately after 3 failed login attempts, while allowing up to 10 failed attempts before any restriction.

## User Stories (PM)
### US-1 (`run_id: eval_eval-13_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Verify account credentials and prevent unauthorized access.
- **Benefit:** Secure authentication against brute force attacks.
- **Acceptance Criteria:**
  - User is not logged in when session expires or fails verification.
  - Session timeout triggers immediate lockout after 3 failed attempts.
  - Lockout duration resets to 10 attempts if account is locked out for 5 consecutive days.
  - Admin can manually reset password via UI element 'Reset Password'.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: Login Attempt (`run_id: eval_eval-13_artifacts_v2`)
- **Given:** User attempts to login with valid credentials.
- **When:** Session expires or fails verification within 30 seconds.
- **Then:** Account is locked and session invalidated.

### AC-2: Login Attempt (`run_id: eval_eval-13_artifacts_v2`)
- **Given:** User attempts to login with invalid credentials.
- **When:** Session expires or fails verification within 30 seconds.
- **Then:** Account is locked and session invalidated.

### AC-3: Login Attempt (`run_id: eval_eval-13_artifacts_v2`)
- **Given:** User attempts to login with valid credentials after lockout period.
- **When:** Lockout period resets to 10 attempts.
- **Then:** Account is unlocked and session restored.

### AC-4: Login Attempt (`run_id: eval_eval-13_artifacts_v2`)
- **Given:** User attempts to login with valid credentials after lockout period.
- **When:** Lockout period resets to 10 attempts.
- **Then:** Account is unlocked and session restored.

## Implementation Plan (Developer — `run_id: eval_eval-13_artifacts_v2`)
### Frontend
- Implement 'Reset Password' UI element in login flow.
- Add lockout timeout logic for sessions expiring within 30 seconds.
- Update session management to track failed attempts per user account.

### Backend
- Implement rate limiting on login endpoints.
- Store failed attempt counts per user account in database.
- Handle lockout transitions between frontend and backend.

### Data
- Update audit logs for all failed login attempts.
- Track lockout duration for 5 consecutive days.

### APIs
- Create API endpoint to reset password after lockout period.
- Implement rate limiting on login endpoints.

### Dependencies
- User authentication service
- Session management service

### Risks
- Risk of account compromise during lockout transition.
- Risk of data leakage if lockout logic is misconfigured.

## QA Test Cases
### QA-1 [positive]: Successful Login Verification (`run_id: eval_eval-13_artifacts_v2`)
- **Steps:**
  1. User enters valid credentials.
  2. Session expires within 30 seconds.
  3. Account is locked after 3 failed attempts.
- **Expected Result:** Account remains locked for 30 seconds.

### QA-2 [positive]: Invalid Credentials Rejection (`run_id: eval_eval-13_artifacts_v2`)
- **Steps:**
  1. User enters invalid credentials.
  2. Session expires within 30 seconds.
  3. Account is locked after 3 failed attempts.
- **Expected Result:** Account remains locked for 30 seconds.

### QA-3 [negative]: Lockout Period Reset (`run_id: eval_eval-13_artifacts_v2`)
- **Steps:**
  1. User enters valid credentials after lockout period resets.
  2. Account is unlocked and session restored.
- **Expected Result:** Account is unlocked and session restored.

### QA-4 [negative]: Lockout Period Reset (Invalid Credentials) (`run_id: eval_eval-13_artifacts_v2`)
- **Steps:**
  1. User enters invalid credentials after lockout period resets.
  2. Account is locked and session invalidated.
- **Expected Result:** Account remains locked for 30 seconds.

### QA-5 [negative]: Lockout Period Reset (Invalid Credentials) (`run_id: eval_eval-13_artifacts_v2`)
- **Steps:**
  1. User enters invalid credentials after lockout period resets.
  2. Account is locked and session invalidated.
- **Expected Result:** Account remains locked for 30 seconds.

## Context-Rich Developer Prompt
Implement account lockout logic to prevent brute force attacks. Track failed login attempts per user account, allowing up to 10 attempts before restriction. Ensure session timeouts trigger immediate lockout after 3 failed attempts.

## Client Progress Update
User accounts are being locked immediately after 3 failed login attempts. Up to 10 failed attempts are allowed before any restriction is applied.

## Release Notes
Implemented account lockout logic for brute force protection. Lockout duration resets to 10 attempts if account is locked out for 5 consecutive days.
