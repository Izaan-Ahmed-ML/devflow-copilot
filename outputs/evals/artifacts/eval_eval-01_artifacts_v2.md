# Engineering Artifacts — Run `eval_eval-01_artifacts_v2`

- **Created (UTC):** 2026-11-27T19:38:06.316339+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `text_only`
- **Source Summary:** Users log in with email and password, reset forgotten passwords, and lock accounts after 5 failed attempts.

## User Stories (PM)
### US-01 (`run_id: eval_eval-01_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Access the dashboard and perform login operations.
- **Benefit:** Standard user functionality to access system resources.
- **Acceptance Criteria:**
  - Login with valid email and password returns 200 OK.
  - Logout action successfully terminates session.
  - Dashboard loads after successful authentication.

### US-02 (`run_id: eval_eval-01_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Reset a forgotten password using the provided link.
- **Benefit:** Secure recovery of account credentials via email verification.
- **Acceptance Criteria:**
  - User receives an email with a reset link within 15 minutes.
  - Clicking the link triggers a password reset process.
  - New password is set and locked after successful completion.

### US-03 (`run_id: eval_eval-01_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Lock an account after 5 failed login attempts.
- **Benefit:** Security enforcement against unauthorized access.
- **Acceptance Criteria:**
  - User receives a lockout message within 1 minute of failure.
  - User cannot log in until the lockout period expires.
  - Lockout duration is configurable via system settings.

## Given / When / Then Criteria (QA & Alignment)
### AC-01: Successful Login Flow (`run_id: eval_eval-01_artifacts_v2`)
- **Given:** User enters valid email and password into the login form.
- **When:** The system validates credentials and returns a successful response.
- **Then:** The user is redirected to the dashboard with an authenticated session.

### AC-02: Password Reset Flow (`run_id: eval_eval-01_artifacts_v2`)
- **Given:** User enters forgotten password details in the recovery form.
- **When:** The system generates a time-limited email link and sends it to the user.
- **Then:** User receives the email containing the reset link within 15 minutes.

### AC-03: Account Lockout Flow (`run_id: eval_eval-01_artifacts_v2`)
- **Given:** User attempts login multiple times without success.
- **When:** The system detects repeated failed attempts and initiates lockout.
- **Then:** User receives a lockout message indicating the current duration.

## Implementation Plan (Developer — `run_id: eval_eval-01_artifacts_v2`)
### Frontend
- Implement email sending service for password reset link generation.
- Create UI element for login form with validation logic.
- Build dashboard component with session management.
- Add lockout message display to user interface.

### Backend
- Develop API endpoint for password reset with time-limited email delivery.
- Implement rate limiting for login attempts to trigger lockout.
- Create service layer for sending and validating reset links.
- Handle session expiration and refresh logic.

### Data
- Store user credentials in secure database tables.
- Maintain audit logs for failed login attempts and lockouts.
- Implement email delivery queue for password reset requests.

### APIs
- POST /api/password-reset
- GET /api/lockout-status
- PUT /api/session-refresh

### Dependencies
- _None listed_

### Risks
- Email delivery failures due to rate limiting.
- Account lockout exceeding configured duration.
- Security breach if reset link is intercepted.

## QA Test Cases
### QA-01 [positive]: Successful Login Validation (`run_id: eval_eval-01_artifacts_v2`)
- **Steps:**
  1. User enters valid email and password.
  2. System validates credentials.
  3. Redirect to dashboard.
- **Expected Result:** User is redirected to the dashboard with a successful session token.

### QA-02 [negative]: Invalid Credentials Error (`run_id: eval_eval-01_artifacts_v2`)
- **Steps:**
  1. User enters incorrect email and password.
  2. System rejects login attempt.
  3. No redirect to dashboard.
- **Expected Result:** Error response indicating invalid credentials.

### QA-03 [negative]: Invalid Email Format Error (`run_id: eval_eval-01_artifacts_v2`)
- **Steps:**
  1. User enters a non-existent email address.
  2. System validates format and rejects login.
  3. No redirect to dashboard.
- **Expected Result:** Error response indicating invalid email format.

### QA-04 [negative]: Invalid Password Error (`run_id: eval_eval-01_artifacts_v2`)
- **Steps:**
  1. User enters a valid-looking password but it is incorrect.
  2. System rejects login attempt.
  3. No redirect to dashboard.
- **Expected Result:** Error response indicating invalid password.

### QA-05 [negative]: Invalid Email Link Error (`run_id: eval_eval-01_artifacts_v2`)
- **Steps:**
  1. User clicks a link that does not exist.
  2. System rejects the request.
  3. No redirect to dashboard.
- **Expected Result:** Error response indicating invalid email link.

## Context-Rich Developer Prompt
Generate secure, valid JSON artifacts for the login, password reset, and lockout requirements. Ensure all acceptance criteria are met and risks are addressed in implementation plan.

## Client Progress Update
Initial artifact generation completed. All user stories, given/when/then scenarios, and test cases have been drafted with non-empty IDs and criteria.

## Release Notes
Artifacts generated for the evaluation artifacts v2 run. Login, password reset, and account lockout flows are now documented in the implementation plan.
