# Engineering Artifacts — Run `eval_eval-23_artifacts_v2`

- **Created (UTC):** 2026-11-27T21:22:46.410412+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `text_only`
- **Source Summary:** Schedule a recurring weekly summary email for active projects.

## User Stories (PM)
### US-1 (`run_id: eval_eval-23_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Receive weekly summary email for active projects.
- **Benefit:** Stay informed about project status and resource allocation.
- **Acceptance Criteria:**
  - Email sent within 24 hours of project completion.
  - Content includes all active projects with their status.
  - No duplicate entries in the same week.
  - Subject line clearly indicates 'Weekly Summary'.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User logs into project portal (`run_id: eval_eval-23_artifacts_v2`)
- **Given:** User is logged in with valid credentials.
- **When:** Weekly summary email is generated and sent to the registered user's address.
- **Then:** The user receives a formatted email containing their active projects.

### AC-2: User logs into project portal (`run_id: eval_eval-23_artifacts_v2`)
- **Given:** User is logged in with valid credentials.
- **When:** Weekly summary email for all active projects is generated and sent to the registered user's address.
- **Then:** The user receives a formatted email containing their active projects.

## Implementation Plan (Developer — `run_id: eval_eval-23_artifacts_v2`)
### Frontend
- Create HTML template with embedded JavaScript for email generation.
- Implement API endpoint to fetch project status from backend.
- Integrate SMTP service for sending emails to registered users.

### Backend
- Create database table 'projects' with columns: id, project_name, active_projects_count, last_updated.
- Create API endpoint GET /api/projects/summary that returns list of active projects.
- Create API endpoint POST /api/projects/update_status that increments active count and updates timestamp.

### Data
- Ensure 'active_projects' table is updated weekly with new project statuses.
- Implement cron job or scheduled task to run the summary generation script every Monday at 9:00 AM UTC.

### APIs
- Create API endpoint GET /api/projects/summary that returns list of active projects.
- Create API endpoint POST /api/projects/update_status that increments active count and updates timestamp.

### Dependencies
- SMTP service availability
- Database connectivity

### Risks
- Email delivery failures due to network issues or server overload.
- Data inconsistency if project statuses are not updated weekly.

## QA Test Cases
### QA-1 [positive]: Weekly Summary Email Sent Successfully (`run_id: eval_eval-23_artifacts_v2`)
- **Steps:**
  1. User logs into project portal.
  2. Check if email is received within 24 hours of project completion.
  3. Verify content includes all active projects with their status.
- **Expected Result:** User receives a formatted email containing their active projects.

### QA-2 [negative]: Weekly Summary Email Sent Without Active Projects (`run_id: eval_eval-23_artifacts_v2`)
- **Steps:**
  1. User logs into project portal.
  2. Check if email is received within 24 hours of project completion.
  3. Verify content does not include active projects.
- **Expected Result:** User receives an empty or incomplete email.

### QA-3 [negative]: Weekly Summary Email Sent to Non-Registered User (`run_id: eval_eval-23_artifacts_v2`)
- **Steps:**
  1. User logs into project portal.
  2. Check if email is received within 24 hours of project completion.
  3. Verify recipient address matches registered user's address.
- **Expected Result:** Email is not sent or contains incorrect recipient.

### QA-4 [negative]: Weekly Summary Email Sent to User with Duplicate Projects (`run_id: eval_eval-23_artifacts_v2`)
- **Steps:**
  1. User logs into project portal.
  2. Check if email is received within 24 hours of project completion.
  3. Verify content includes duplicate entries.
- **Expected Result:** Email contains duplicate entries in the same week.

## Context-Rich Developer Prompt
Generate a weekly summary email for active projects. The email must include all active projects with their status, sent within 24 hours of project completion, to the registered user's address.

## Client Progress Update
Initial draft generated based on observed facts and assumed details. No specific deliverables provided yet.

## Release Notes
Draft release notes for the Weekly Summary Email feature. Includes implementation plan, QA test cases, and developer prompt.
