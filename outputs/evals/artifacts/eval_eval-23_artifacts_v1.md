# Engineering Artifacts — Run `eval_eval-23_artifacts_v1`

- **Created (UTC):** 2026-11-27T21:20:12.516967+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Schedule a recurring weekly summary email for active projects.

## User Stories (PM)
### US-1 (`run_id: eval_eval-23_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Receive weekly summary email for active projects.
- **Benefit:** Ensure active project visibility and timely updates.
- **Acceptance Criteria:**
  - Email sent to registered users within 24 hours of schedule start.
  - No duplicate emails sent to the same user on consecutive days.
  - Weekly summary includes only active projects, not inactive ones.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User receives weekly summary email (`run_id: eval_eval-23_artifacts_v1`)
- **Given:** Registered user with active project list.
- **When:** Weekly schedule starts and user logs in.
- **Then:** Email containing active projects is sent to registered user.

### AC-2: User receives duplicate email (`run_id: eval_eval-23_artifacts_v1`)
- **Given:** Registered user with active project list.
- **When:** Weekly schedule starts and user logs in.
- **Then:** No duplicate emails are sent to the same registered user.

### AC-3: User receives inactive project email (`run_id: eval_eval-23_artifacts_v1`)
- **Given:** Registered user with active project list.
- **When:** Weekly schedule starts and user logs in.
- **Then:** Email containing only active projects is sent to registered user.

## Implementation Plan (Developer — `run_id: eval_eval-23_artifacts_v1`)
### Frontend
- Create email template with project list and subject line.
- Implement email service for sending scheduled emails.

### Backend
- Create API endpoint to fetch active projects.
- Implement cron job or scheduler to trigger weekly schedule.

### Data
- Store active projects in database for retrieval.
- Maintain user list for recipient validation.

### APIs
- POST /projects/active
- GET /projects/active

### Dependencies
- _None listed_

### Risks
- Email service may fail during scheduled runs.
- Database connection timeout during peak hours.

## QA Test Cases
### QA-1 [positive]: Weekly summary email sent successfully (`run_id: eval_eval-23_artifacts_v1`)
- **Steps:**
  1. User logs in as registered user.
  2. Schedule starts at 09:00 AM UTC.
  3. Email template is generated and sent.
- **Expected Result:** Registered user receives weekly summary email containing active projects.

### QA-2 [negative]: Duplicate emails sent to same user (`run_id: eval_eval-23_artifacts_v1`)
- **Steps:**
  1. User logs in as registered user.
  2. Schedule starts at 09:00 AM UTC.
  3. Email is generated and sent.
- **Expected Result:** No duplicate emails are sent to the same registered user.

### QA-3 [negative]: Inactive project email included in summary (`run_id: eval_eval-23_artifacts_v1`)
- **Steps:**
  1. User logs in as registered user.
  2. Schedule starts at 09:00 AM UTC.
  3. Email is generated and sent.
- **Expected Result:** Email contains only active projects, not inactive ones.

## Context-Rich Developer Prompt
Generate a weekly summary email for active projects. The email must be sent to registered users within 24 hours of the schedule start. Ensure no duplicate emails are sent to the same user on consecutive days. Include only active projects in the summary, not inactive ones. Handle timezone handling and retry behavior based on absent_or_unclear factors.

## Client Progress Update
Requirement specification for recurring weekly summary email is defined with acceptance criteria for successful delivery, non-duplicate sending, and exclusion of inactive projects. Implementation plan outlines frontend template and backend API endpoints. Open questions include specific timezone handling, recipient list management, and retry behavior configuration.

## Release Notes
Release v1.0 includes specification for recurring weekly summary email for active projects. No code implementation or deployment details provided. Requires user stories, acceptance criteria, and QA test cases to be finalized before release.
