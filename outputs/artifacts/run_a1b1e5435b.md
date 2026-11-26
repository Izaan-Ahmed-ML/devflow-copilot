# Engineering Artifacts — Run `run_a1b1e5435b`

- **Created (UTC):** 2026-11-26T18:52:10.378828+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Users log in with email and password, reset forgotten passwords, and lock accounts after 5 failed attempts.

## User Stories (PM)
### US-1 (`run_id: run_a1b1e5435b`)
- **Role:** As a <role>
- **Goal:** I want to log in with email and password, reset forgotten passwords, and lock accounts after 5 failed attempts.
- **Benefit:** To ensure account security and user experience consistency across all login scenarios.
- **Acceptance Criteria:**
  - Successful login via email/password
  - Password reset link sent to email address
  - Account locked after 5 failed password attempts

### US-2 (`run_id: run_a1b1e5435b`)
- **Role:** As a <role>
- **Goal:** I want to reset my forgotten password and lock accounts after 5 failed attempts.
- **Benefit:** To provide a consistent, automated recovery process for all affected users.
- **Acceptance Criteria:**
  - User can access their email inbox
  - Reset link is sent to user's email address
  - Account remains locked after 5 failed attempts

## Given / When / Then Criteria (QA & Alignment)
### AC-1: Successful login via email/password (`run_id: run_a1b1e5435b`)
- **Given:** User has an active account with a valid email and password
- **When:** User submits the login credentials in the UI
- **Then:** User is redirected to the login page with success message

### AC-2: Password reset via email link (`run_id: run_a1b1e5435b`)
- **Given:** User has forgotten their password and is logged in
- **When:** User clicks the 'Forgot Password' link on the login page
- **Then:** User receives an email with a link to reset their password

### AC-3: Account locked after 5 failed attempts (`run_id: run_a1b1e5435b`)
- **Given:** User has attempted to log in 5 times with incorrect credentials
- **When:** The system detects the 5th failure and initiates the lockout process
- **Then:** User is redirected to a 'Lock Out' page where they must enter their password again

### AC-4: Password reset link sent to email address (`run_id: run_a1b1e5435b`)
- **Given:** User has forgotten their password and is logged in
- **When:** The system sends a reset link to the user's registered email address
- **Then:** User receives an email with the reset link

### AC-5: Account remains locked after 5 failed attempts (`run_id: run_a1b1e5435b`)
- **Given:** User has attempted to log in 5 times with incorrect credentials
- **When:** The system detects the 5th failure and initiates the lockout process
- **Then:** User is redirected to a 'Lock Out' page where they must enter their password again

## Implementation Plan (Developer — `run_id: run_a1b1e5435b`)
### Frontend
- Login UI component with email/password fields and lockout indicator

### Backend
- Password reset service endpoint
- Lockout logic service
- Database schema for failed attempts tracking

### Data
- User login history table
- Email inbox storage
- Failed attempt counter database

### APIs
- /api/login
- /api/password-reset
- /api/lockout

### Dependencies
- _None listed_

### Risks
- _None listed_

## QA Test Cases
### QA-1 [positive]: Successful login via email/password (`run_id: run_a1b1e5435b`)
- **Steps:**
  1. User enters valid email and password
- **Expected Result:** User is redirected to the login page with success message

### QA-2 [positive]: Password reset link sent to email address (`run_id: run_a1b1e5435b`)
- **Steps:**
  1. User clicks 'Forgot Password' link
- **Expected Result:** User receives an email with a link to reset their password

### QA-3 [positive]: Account remains locked after 5 failed attempts (`run_id: run_a1b1e5435b`)
- **Steps:**
  1. User enters 6 incorrect passwords
- **Expected Result:** User is redirected to a 'Lock Out' page where they must enter their password again

### QA-4 [negative]: Login fails with invalid email format (`run_id: run_a1b1e5435b`)
- **Steps:**
  1. User enters invalid email address
- **Expected Result:** Login attempt is rejected and user sees an error message

### QA-5 [negative]: Password reset link not sent to email address (`run_id: run_a1b1e5435b`)
- **Steps:**
  1. User clicks 'Forgot Password' link
- **Expected Result:** No email is received and user cannot reset password

### QA-6 [negative]: Account locked after 4 failed attempts (`run_id: run_a1b1e5435b`)
- **Steps:**
  1. User enters 5 incorrect passwords
- **Expected Result:** User is redirected to a 'Lock Out' page where they must enter their password again

### QA-7 [negative]: Account locked after 6 failed attempts (`run_id: run_a1b1e5435b`)
- **Steps:**
  1. User enters 6 incorrect passwords
- **Expected Result:** User is redirected to a 'Lock Out' page where they must enter their password again

## Context-Rich Developer Prompt
A concise, context-rich implementation prompt for a developer referencing the facts, assumptions, and open gaps. Focus on ensuring the email-based password reset flow works correctly while maintaining the strict 5-attempt lockout policy. Address potential edge cases where the lockout logic might not trigger properly or where the reset link delivery fails. Ensure the frontend UI accurately reflects the 'Lock Out' state for users who have exceeded their limit.

## Client Progress Update
Current status: Account security and password recovery are fully implemented with a strict 5-attempt lockout policy. The email-based password reset flow is active and functional. Pending items include finalizing the frontend UI for the Lock Out state and ensuring all edge cases in the QA tests pass without false positives. Next steps involve client sign-off on the Lock Out interface and testing of the full login flow with varied credentials.

## Release Notes
Implemented email-based password reset functionality.
Enforced strict 5-attempt lockout policy for all accounts.
Added UI element to reflect 'Lock Out' state after exceeding limit.
Known caveats: Email delivery reliability and exact lockout duration not fully specified in source context.
