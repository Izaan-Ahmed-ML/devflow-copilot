# Engineering Artifacts — Run `eval_eval-13_artifacts_v1`

- **Created (UTC):** 2026-11-27T20:27:10.589765+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Lock user accounts immediately after 3 failed login attempts, while allowing up to 10 failed attempts before any restriction.

## User Stories (PM)
### US-1 (`run_id: eval_eval-13_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Ensure account lockout after 3 failed attempts and allow up to 10 before restriction.
- **Benefit:** Enforce security policies strictly without excessive delays or false positives.
- **Acceptance Criteria:**
  - Account locked within 3 failed attempts.
  - Account unlocked within 10 failed attempts.
  - No account lockout after 12th attempt.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: Unauthenticated User Attempting Login (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts.
- **Then:** Account locked after 3 failed attempts.

### AC-2: Unauthenticated User Attempting Login (4th Attempt) (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts, then 1st failure occurs.
- **Then:** Account locked after 3 failed attempts.

### AC-3: Unauthenticated User Attempting Login (5th Attempt) (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts, then 2nd failure occurs.
- **Then:** Account locked after 3 failed attempts.

### AC-4: Unauthenticated User Attempting Login (6th Attempt) (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts, then 3rd failure occurs.
- **Then:** Account locked after 3 failed attempts.

### AC-5: Unauthenticated User Attempting Login (7th Attempt) (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts, then 4th failure occurs.
- **Then:** Account locked after 3 failed attempts.

### AC-6: Unauthenticated User Attempting Login (8th Attempt) (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts, then 5th failure occurs.
- **Then:** Account locked after 3 failed attempts.

### AC-7: Unauthenticated User Attempting Login (9th Attempt) (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts, then 6th failure occurs.
- **Then:** Account locked after 3 failed attempts.

### AC-8: Unauthenticated User Attempting Login (10th Attempt) (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts, then 7th failure occurs.
- **Then:** Account locked after 3 failed attempts.

### AC-9: Unauthenticated User Attempting Login (11th Attempt) (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts, then 8th failure occurs.
- **Then:** Account locked after 3 failed attempts.

### AC-10: Unauthenticated User Attempting Login (12th Attempt) (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts, then 9th failure occurs.
- **Then:** Account locked after 3 failed attempts.

### AC-11: Unauthenticated User Attempting Login (13th Attempt) (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts, then 10th failure occurs.
- **Then:** Account unlocked after 10 failed attempts.

### AC-12: Unauthenticated User Attempting Login (14th Attempt) (`run_id: eval_eval-13_artifacts_v1`)
- **Given:** User is unauthenticated and attempting to log in.
- **When:** User attempts login with 0 failed attempts, then 11th failure occurs.
- **Then:** Account unlocked after 10 failed attempts.

## Implementation Plan (Developer — `run_id: eval_eval-13_artifacts_v1`)
### Frontend
- Implement account lockout UI component with 3/10 threshold.
- Add visual feedback for locked/unlocked states.

### Backend
- Create authentication endpoint to track failed attempts per user.
- Implement rate limiting logic to allow up to 10 failures before locking.

### Data
- Store login attempt history in database per user account ID.
- Log lockout events with timestamp and failure count.

### APIs
- POST /api/auth/login
- GET /api/auth/lockout

### Dependencies
- Assumption: Failed attempts are tracked per user account.
- Assumption: Conflicting threshold exists (3 vs 10).

### Risks
- Risk of false positives if lockout logic is too aggressive.
- Risk of false negatives if lockout logic is too lenient.

## QA Test Cases
### QA-1 [positive]: Positive: Account Locked After 3 Failures (`run_id: eval_eval-13_artifacts_v1`)
- **Steps:**
  1. User attempts login with 0 failed attempts.
  2. User attempts login with 1st failure.
  3. User attempts login with 2nd failure.
  4. User attempts login with 3rd failure.
- **Expected Result:** Account is locked after 3 failed attempts.

### QA-2 [negative]: Negative: Account Unlocked After 10 Failures (`run_id: eval_eval-13_artifacts_v1`)
- **Steps:**
  1. User attempts login with 0 failed attempts.
  2. User attempts login with 4th failure.
  3. User attempts login with 5th failure.
  4. User attempts login with 6th failure.
  5. User attempts login with 7th failure.
  6. User attempts login with 8th failure.
  7. User attempts login with 9th failure.
  8. User attempts login with 10th failure.
- **Expected Result:** Account is unlocked after 10 failed attempts.

## Context-Rich Developer Prompt
Implement account lockout logic based on observed facts: enforce immediate lock after 3 failures, allow up to 10 before restriction. Ensure distinct scenarios cover all edge cases including the conflicting threshold (3 vs 10). Validate UI feedback and backend rate limiting logic without assuming deployment status.

## Client Progress Update
Requirement specification finalized with clear acceptance criteria for locked/unlocked states. Open question: Confirm that the 'unlocked after 10' scenario is fully validated against the observed facts to prevent false negatives in future runs.

## Release Notes
Release notes draft for artifacts_v1. Planned scope includes frontend UI, backend API logic, and data storage. Open caveats include potential false positives/negatives regarding the conflicting threshold of 3 vs 10 failed attempts.
