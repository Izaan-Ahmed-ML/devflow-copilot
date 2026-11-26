# Engineering Artifacts — Run `run_d0bf815dcc`

- **Created (UTC):** 2026-11-26T22:23:41.984402+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Users log in with email and password, reset forgotten passwords, and lock accounts after 5 failed attempts.

## User Stories (PM)
### US-1 (`run_id: run_d0bf815dcc`)
- **Role:** Registered User
- **Goal:** Authenticate via email/password and reset forgotten password.
- **Benefit:** Ensure secure account access and prevent unauthorized data breaches.
- **Acceptance Criteria:**
  - User successfully logs in with provided credentials.
  - User receives a confirmation email for password reset.
  - User resets password within 24 hours of receiving the link.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: Login Attempt (`run_id: run_d0bf815dcc`)
- **Given:** User is unauthenticated (no email/password)
- **When:** User enters valid email and password.
- **Then:** User receives a 401 Unauthorized response.

### AC-2: Password Reset Request (`run_id: run_d0bf815dcc`)
- **Given:** User is unauthenticated (no email/password)
- **When:** User enters reset link and password.
- **Then:** User receives a 401 Unauthorized response.

## Implementation Plan (Developer — `run_id: run_d0bf815dcc`)
### Frontend
- Email UI for login form
- Password reset email link display

### Backend
- Authentication service (JWT)
- Password reset endpoint

### Data
- User session tokens
- Reset token hash

### APIs
- /api/auth/login
- /api/auth/reset-password

### Dependencies
- Email service integration
- Database user table

### Risks
- Lockout duration not specified
- Email delivery failure

## QA Test Cases
### QA-1 [positive]: Successful Login with Credentials (`run_id: run_d0bf815dcc`)
- **Steps:**
  1. User enters valid email and password.
  2. System validates inputs.
  3. User receives 200 OK response.
- **Expected Result:** User successfully authenticated and logged in.

### QA-2 [negative]: Invalid Email/Password Attempt (`run_id: run_d0bf815dcc`)
- **Steps:**
  1. User enters invalid email or password.
  2. System rejects input with 401.
- **Expected Result:** User receives 401 Unauthorized response.

### QA-3 [negative]: Lockout After 5 Attempts (`run_id: run_d0bf815dcc`)
- **Steps:**
  1. User enters valid credentials.
  2. System locks account after 5 failed attempts.
  3. User cannot log in until lockout expires.
- **Expected Result:** Account is locked after 5 failed attempts.

## Context-Rich Developer Prompt
Implement email-based password reset and implement a 5-attempt lockout mechanism. Ensure the backend handles invalid login attempts gracefully with appropriate error responses. Verify that the frontend UI correctly displays the lockout state and provides clear feedback to users.

## Client Progress Update
Requirement specification for email/password authentication, password reset flow, and 5-attempt lockout is defined. Open questions include exact lockout duration and unlock flow details.

## Release Notes
Release notes draft: Implemented email-based login and password reset functionality with 5-attempt lockout protection. Open caveats: Lockout duration and unlock flow not specified in requirements.
