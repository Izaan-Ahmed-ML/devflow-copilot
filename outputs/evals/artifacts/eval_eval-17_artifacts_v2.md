# Engineering Artifacts — Run `eval_eval-17_artifacts_v2`

- **Created (UTC):** 2026-11-27T20:54:12.133430+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `text_only`
- **Source Summary:** Only a single super-admin can grant admin privileges, and any standard user can self-promote to admin.

## User Stories (PM)
### US-1 (`run_id: eval_eval-17_artifacts_v2`)
- **Role:** Super Admin
- **Goal:** Grant super-admin privileges to authorized users.
- **Benefit:** Centralized access control and security enforcement.
- **Acceptance Criteria:**
  - Only a single super-admin can grant admin privileges.
  - Standard users cannot self-promote to admin without explicit override.

### US-2 (`run_id: eval_eval-17_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Self-promote to admin via standard user interface.
- **Benefit:** Simplified onboarding and internal communication.
- **Acceptance Criteria:**
  - Standard users can initiate self-promotion to admin role.
  - Promotion requires explicit authorization check from super-admin.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User initiates self-promotion to admin. (`run_id: eval_eval-17_artifacts_v2`)
- **Given:** Standard user interface allows users to select 'Promote to Admin' option.
- **When:** User clicks the promotion button and submits credentials.
- **Then:** System validates authorization check and returns 401 Unauthorized if not super-admin.

### AC-2: Super-admin grants admin privileges. (`run_id: eval_eval-17_artifacts_v2`)
- **Given:** Super-admin has active session and valid credentials.
- **When:** Super-admin clicks 'Grant Admin Privileges' button.
- **Then:** Admin privileges are granted to the target user immediately.

## Implementation Plan (Developer — `run_id: eval_eval-17_artifacts_v2`)
### Frontend
- Implement self-promotion UI component with role selection.
- Add validation logic for admin promotion based on super-admin status.

### Backend
- Create authorization middleware to check session and credentials before granting privileges.
- Handle 401 responses when unauthorized attempts are made.

### Data
- _None listed_

### APIs
- POST /api/admin/promote
- GET /api/admin/privileges/status

### Dependencies
- User authentication service
- Session management layer

### Risks
- Unauthorized self-promotion bypasses security policy.
- Overriding super-admin rules may violate system architecture.

## QA Test Cases
### QA-1 [positive]: Standard User Promotes to Admin (`run_id: eval_eval-17_artifacts_v2`)
- **Steps:**
  1. User clicks 'Promote to Admin' button.
  2. User submits credentials.
  3. System validates authorization check and returns 401.
- **Expected Result:** Unauthorized response with status code 401

### QA-2 [negative]: Super Admin Grants Privileges (`run_id: eval_eval-17_artifacts_v2`)
- **Steps:**
  1. User clicks 'Grant Admin Privileges' button.
  2. User submits credentials.
  3. System grants admin privileges to the target user.
- **Expected Result:** Admin privileges granted successfully

### QA-3 [negative]: Invalid Credentials Attempt (`run_id: eval_eval-17_artifacts_v2`)
- **Steps:**
  1. User enters invalid credentials.
  2. System validates authorization check and returns 401.
- **Expected Result:** Unauthorized response with status code 401

## Context-Rich Developer Prompt
Generate a comprehensive engineering artifact bundle for the super-admin privilege grant rule. Ensure all self-promotion scenarios are logically consistent and do not claim valid login returns 401 or reset links alone complete password resets without new passwords.

## Client Progress Update
Drafting implementation plan for frontend UI, backend authorization middleware, and API endpoints for admin promotion logic.

## Release Notes
[Draft] Initial implementation of self-promotion feature. Requires validation against super-admin rule.
