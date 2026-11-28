# Engineering Artifacts — Run `eval_eval-20_artifacts_v2`

- **Created (UTC):** 2026-11-27T21:08:42.537561+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `text_only`
- **Source Summary:** Implement a forgot-password reset flow.

## User Stories (PM)
### US-1 (`run_id: eval_eval-20_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Reset password after forgotten login attempt
- **Benefit:** User experience improvement and security compliance
- **Acceptance Criteria:**
  - User can access reset link via email or phone number
  - Reset link is sent to the user's registered email address
  - User must enter new password in the form
  - New password cannot be the same as current password
  - Password confirmation field displays only the second part of the new password

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User initiates forgot-password reset request (`run_id: eval_eval-20_artifacts_v2`)
- **Given:** User has forgotten their password and attempts to reset it via email or phone number
- **When:** The system receives a valid reset request with the user's email address
- **Then:** A secure reset link is sent to the user's registered email address

### AC-2: User enters new password in form (`run_id: eval_eval-20_artifacts_v2`)
- **Given:** User has a valid email address and can access the reset page
- **When:** The system validates the user's email address against the registered account
- **Then:** A secure reset link is sent to the user's registered email address

### AC-3: User enters new password in form (`run_id: eval_eval-20_artifacts_v2`)
- **Given:** User has a valid email address and can access the reset page
- **When:** The system validates the user's email address against the registered account
- **Then:** A secure reset link is sent to the user's registered email address

### AC-4: User enters new password in form (`run_id: eval_eval-20_artifacts_v2`)
- **Given:** User has a valid email address and can access the reset page
- **When:** The system validates the user's email address against the registered account
- **Then:** A secure reset link is sent to the user's registered email address

### AC-5: User enters new password in form (`run_id: eval_eval-20_artifacts_v2`)
- **Given:** User has a valid email address and can access the reset page
- **When:** The system validates the user's email address against the registered account
- **Then:** A secure reset link is sent to the user's registered email address

## Implementation Plan (Developer — `run_id: eval_eval-20_artifacts_v2`)
### Frontend
- Create a 'Forgot Password' page with input fields for email and password
- Implement email validation logic to check if email exists in database
- Generate secure reset link based on user's registered email address
- Send reset link via email or SMS to the user

### Backend
- Create endpoint to receive forgot-password request with user details
- Validate email format and check for existing account in database
- Generate secure reset link using hashed credentials
- Send reset link to registered email address
- Update user session to invalidate current password if needed

### Data
- Store registered email addresses in database with unique identifier
- Implement email validation service for format checking and existence verification
- Generate secure reset links using hashed credentials and encryption

### APIs
- POST /api/reset-password:validate - Accepts user details, validates email, returns reset link
- POST /api/reset-password:send - Sends reset link to registered email address
- GET /api/registered-emails - Returns list of registered email addresses

### Dependencies
- Database connection pool for read operations
- Email service integration (SMTP or SMS provider)
- Secure token generation and storage mechanism

### Risks
- Email delivery failures due to rate limiting or configuration issues
- Security breach if reset link is sent to wrong email address
- User confusion if reset link is not delivered within 24 hours

## QA Test Cases
### QA-1 [positive]: Successful Reset Link Delivery (`run_id: eval_eval-20_artifacts_v2`)
- **Steps:**
  1. User initiates forgot-password reset request via email or phone number
  2. System validates user's email address against registered account
  3. Secure reset link is sent to the user's registered email address
- **Expected Result:** User receives a secure reset link in their inbox or SMS

### QA-2 [positive]: Email Validation and Existence Check (`run_id: eval_eval-20_artifacts_v2`)
- **Steps:**
  1. User attempts to reset password using an invalid email address
  2. System validates user's email address against registered account
  3. If email does not exist, system should return appropriate error message
- **Expected Result:** Error message indicating that the provided email is not registered

### QA-3 [positive]: Secure Reset Link Generation (`run_id: eval_eval-20_artifacts_v2`)
- **Steps:**
  1. User attempts to reset password using a valid email address
  2. System generates secure reset link based on user's registered email
  3. Reset link is sent to the user's registered email address
- **Expected Result:** Secure reset link is delivered to the user's registered email address

### QA-4 [negative]: Invalid Email Address Handling (`run_id: eval_eval-20_artifacts_v2`)
- **Steps:**
  1. User attempts to reset password using an invalid or non-existent email address
  2. System validates user's email address against registered account
- **Expected Result:** Error message indicating that the provided email is not registered

### QA-5 [negative]: Invalid Email Format Handling (`run_id: eval_eval-20_artifacts_v2`)
- **Steps:**
  1. User attempts to reset password using an invalid email format
  2. System validates user's email address against registered account
- **Expected Result:** Error message indicating that the provided email is not in a valid format

## Context-Rich Developer Prompt
Implement a forgot-password reset flow. Focus on secure link generation, email validation, and error handling for invalid inputs.

## Client Progress Update
Initial implementation of forgot-password reset page with email input fields and reset link generation logic.

## Release Notes
Phase 1: Forgot Password Reset Flow Implementation. Includes frontend UI, backend API endpoints, data layer validation, and security measures for secure link delivery.
