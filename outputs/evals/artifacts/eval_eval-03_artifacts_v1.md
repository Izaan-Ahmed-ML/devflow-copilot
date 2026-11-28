# Engineering Artifacts — Run `eval_eval-03_artifacts_v1`

- **Created (UTC):** 2026-11-27T19:43:03.415474+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Users enter a 6-digit TOTP code from an authenticator app after password sign-in.

## User Stories (PM)
### US-1 (`run_id: eval_eval-03_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Verify TOTP code after successful password authentication
- **Benefit:** Ensure device integrity and prevent unauthorized access to stored credentials
- **Acceptance Criteria:**
  - User successfully signs in with provided credentials
  - User enters 6-digit TOTP code from authenticator app
  - System validates code against stored secret

## Given / When / Then Criteria (QA & Alignment)
### AC-1: Login and TOTP Verification (`run_id: eval_eval-03_artifacts_v1`)
- **Given:** User is unauthenticated (no password) or has a backup recovery code
- **When:** User enters 6-digit TOTP code from authenticator app
- **Then:** System validates code against stored secret and confirms successful authentication

### AC-2: Code Entry Failure Handling (`run_id: eval_eval-03_artifacts_v1`)
- **Given:** User enters invalid or expired TOTP code
- **When:** System rejects entry and displays error message
- **Then:** Error message indicates code is invalid, not a system failure

## Implementation Plan (Developer — `run_id: eval_eval-03_artifacts_v1`)
### Frontend
- OTP Code Input Field

### Backend
- TOTP Secret Storage Service

### Data
- Stored TOTP Secrets

### APIs
- POST /auth/login
- POST /auth/verify_code

### Dependencies
- Assumed backup recovery codes at enrollment

### Risks
- Grace period for clock drift and device enrollment flow unspecified
- Backup code validity not explicitly defined

## QA Test Cases
### QA-1 [positive]: Successful Login with Valid TOTP Code (`run_id: eval_eval-03_artifacts_v1`)
- **Steps:**
  1. User enters 6-digit TOTP code from authenticator app
  2. System validates code against stored secret
- **Expected Result:** Authentication successful, user redirected to dashboard

### QA-2 [negative]: Invalid TOTP Code Rejected (`run_id: eval_eval-03_artifacts_v1`)
- **Steps:**
  1. User enters 6-digit TOTP code from authenticator app
  2. System rejects entry with error message
- **Expected Result:** Error message indicates code is invalid

### QA-3 [negative]: Missing Backup Recovery Code (`run_id: eval_eval-03_artifacts_v1`)
- **Steps:**
  1. User enters 6-digit TOTP code from authenticator app
  2. System rejects entry with error message
- **Expected Result:** Error message indicates missing or invalid backup recovery code

## Context-Rich Developer Prompt
Implement frontend OTP input field and backend TOTP secret storage service. Ensure graceful handling of clock drift and device enrollment flow. Verify backup recovery codes are provided at enrollment. Validate incoming TOTP codes against stored secrets with error messages for invalid entries.

## Client Progress Update
Requirement specification is complete. Scope includes login, TOTP verification, code entry failure handling, and backup recovery code validation. Open questions: Grace period for clock drift and device enrollment flow details; Backup code validity definition.

## Release Notes
Release v1.0 of artifacts_v1 documentation. Planned scope covers authentication flow and TOTP verification. Open caveats: Clock drift grace period and backup code validity not explicitly defined in current spec.
