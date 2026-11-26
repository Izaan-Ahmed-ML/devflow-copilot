# Engineering Artifacts — Run `run_390fca5e4b`

- **Created (UTC):** 2026-11-26T22:15:53.924311+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Users log in with email and password, reset forgotten passwords, and lock accounts after 5 failed attempts.

## User Stories (PM)
### US-1 (`run_id: run_390fca5e4b`)
- **Role:** Registered User
- **Goal:** Authenticate via email/password and reset password upon request.
- **Benefit:** Standardize authentication flow and enforce account lockout policies.
- **Acceptance Criteria:**
  - Login succeeds with provided credentials.
  - Email/password login triggers password reset link generation.
  - Password reset link is sent to registered email address.
  - User receives confirmation email after successful reset.
  - Account remains locked for 5 failed attempts.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User initiates email/password login. (`run_id: run_390fca5e4b`)
- **Given:** Unauthenticated user attempting to log in.
- **When:** User submits email and password fields.
- **Then:** System validates credentials and generates a password reset link.

### AC-2: User requests password reset via email. (`run_id: run_390fca5e4b`)
- **Given:** Unauthenticated user requesting password reset.
- **When:** User clicks the link sent to their registered email address.
- **Then:** System verifies email existence and generates a confirmation email.

## Implementation Plan (Developer — `run_id: run_390fca5e4b`)
### Frontend
- Email validation UI component
- Password reset link generation component

### Backend
- Authentication service with lockout logic
- Password reset endpoint handler

### Data
- User email address
- Account lockout status flag

### APIs
- /api/auth/login
- /api/auth/reset-password

### Dependencies
- Assumed: Password reset via email link

### Risks
- Lockout duration and unlock flow not specified
- Email delivery reliability during peak load

## QA Test Cases
### QA-1 [positive]: Successful Login with Credentials (`run_id: run_390fca5e4b`)
- **Steps:**
  1. User enters valid email and password.
  2. System validates input against database.
- **Expected Result:** Login succeeds, user redirected to dashboard.

### QA-2 [positive]: Password Reset via Email Link (`run_id: run_390fca5e4b`)
- **Steps:**
  1. User requests password reset.
  2. System sends email with link to registered email.
  3. User clicks the link and receives confirmation.
- **Expected Result:** Reset link sent, user sees confirmation email.

### QA-3 [negative]: Invalid Credentials Result in Lockout (`run_id: run_390fca5e4b`)
- **Steps:**
  1. User enters incorrect email and password.
  2. System detects invalid credentials.
  3. Account remains locked for 5 failed attempts.
- **Expected Result:** No account unlock occurs despite multiple failures.

## Context-Rich Developer Prompt
Implement email-based password reset flow. Ensure login validates against database, and implement lockout logic to prevent unauthorized access after 5 failed attempts. Verify that the reset link is sent to the registered email address and that the confirmation email is delivered successfully.

## Client Progress Update
Requirement specification for email/password login and account lockout (5 attempts) is defined. Scope includes frontend UI components for login/reset and backend API endpoints. Open question: Determine exact lockout duration and unlock flow implementation details.

## Release Notes
Release notes draft for run_390fca5e4b. Planned scope covers authentication, password reset, and account lockout. Unknowns include specific lockout duration and unlock flow implementation.
