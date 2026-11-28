# Engineering Artifacts — Run `eval_eval-22_artifacts_v1`

- **Created (UTC):** 2026-11-27T21:16:18.299322+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Workspace owners can invite new members by email.

## User Stories (PM)
### US-1 (`run_id: eval_eval-22_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Invite a new workspace member by email.
- **Benefit:** Enables workspace expansion without manual intervention or API key management.
- **Acceptance Criteria:**
  - Email address is valid and not in use.
  - Member role is set to 'workspace_owner' upon acceptance.
  - Invite link expires after 7 days.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: New member accepted via email link. (`run_id: eval_eval-22_artifacts_v1`)
- **Given:** User is logged in as Registered User with no active workspace.
- **When:** User clicks invite button and selects 'Invite new member' from dropdown.
- **Then:** Member account created, role set to 'workspace_owner', and invitation sent to provided email.

### AC-2: Invite link expires after 7 days. (`run_id: eval_eval-22_artifacts_v1`)
- **Given:** User is logged in as Registered User with active workspace.
- **When:** User clicks invite button and selects 'Invite new member' from dropdown.
- **Then:** Member account created, role set to 'workspace_owner', invitation sent to provided email, but link expires after 7 days.

## Implementation Plan (Developer — `run_id: eval_eval-22_artifacts_v1`)
### Frontend
- Create new user account with role 'workspace_owner'
- Generate and send invitation email to provided address

### Backend
- Create member record in workspace database
- Update user role to 'workspace_owner' on success

### Data
- Email content for invite link
- Member account creation response

### APIs
- POST /api/users (for new member creation)
- GET /api/workspace/members (for role lookup)

### Dependencies
- _None listed_

### Risks
- Email delivery failures
- Duplicate member creation

## QA Test Cases
### QA-1 [positive]: New member created successfully with workspace_owner role. (`run_id: eval_eval-22_artifacts_v1`)
- **Steps:**
  1. User logs in as Registered User.
  2. User clicks 'Invite new member' from dropdown.
- **Expected Result:** Member account created, role set to 'workspace_owner', invitation sent.

### QA-2 [negative]: Invite link expires after 7 days. (`run_id: eval_eval-22_artifacts_v1`)
- **Steps:**
  1. User logs in as Registered User with active workspace.
  2. User clicks 'Invite new member' from dropdown.
- **Expected Result:** Member account created, role set to 'workspace_owner', invitation sent, but link expires after 7 days.

### QA-3 [positive]: New member created with default role 'member' (if not specified). (`run_id: eval_eval-22_artifacts_v1`)
- **Steps:**
  1. User logs in as Registered User.
  2. User clicks 'Invite new member' from dropdown.
- **Expected Result:** Member account created, role set to 'member', invitation sent.

## Context-Rich Developer Prompt
Implement email-based workspace owner invite system. Users must create a new user account with role 'workspace_owner'. Upon acceptance, generate and send an invitation email to the provided address. Ensure member records are created in the database with the correct role. Validate that invite links expire after 7 days.

## Client Progress Update
Requirement specification for Workspace Owner Invite is defined. User Stories US-1 cover goal and criteria. Implementation plan outlines frontend (create user), backend (database update, email generation), and data flow. QA cases cover positive success and negative expiration scenarios. No code implementation or deployment has occurred yet.

## Release Notes
Release v1.0: Define Workspace Owner Invite functionality. Users must create a new account with role 'workspace_owner' upon invitation. Invitation links expire after 7 days. Database records created with correct role. Email delivery and validation handled in backend.
