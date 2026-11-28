# Engineering Artifacts — Run `run_b7a3791eba`

- **Created (UTC):** 2026-11-28T18:41:49.446639+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `combined`
- **Source Summary:** Client requires a webhook receiver endpoint (POST /webhooks/invoices) with HMAC validation, PostgreSQL persistence, and exponential backoff retry logic for failed ERP syncs.

## User Stories (PM)
### US-01 (`run_id: run_b7a3791eba`)
- **Role:** Registered User
- **Goal:** Verify invoice webhook configuration and enable retry logic.
- **Benefit:** Ensure ERP syncs do not fail due to missing or invalid HTTP headers.
- **Acceptance Criteria:**
  - Webhook endpoint POST /webhooks/invoices is accessible via curl with valid Content-Type: application/json
  - HMAC validation header (HMAC-SHA256) is present in the request body
  - Retry history timeline is visible and clickable at the bottom of the dashboard
  - Dashboard displays webhook status (Success/Pending/Failed)

### US-02 (`run_id: run_b7a3791eba`)
- **Role:** Registered User
- **Goal:** Configure retry backoff logic for failed ERP syncs.
- **Benefit:** Implement exponential backoff to prevent cascading failures during high-volume transactions.
- **Acceptance Criteria:**
  - Retry history timeline includes a 'Backoff Cap' section with numeric values (e.g., 10, 30, 60 seconds)
  - Dead-letter alert channel is configured in the webhook configuration
  - Retention period for raw payloads is set to at least 7 days

## Given / When / Then Criteria (QA & Alignment)
### AC-1: Verify Webhook Endpoint Configuration (`run_id: run_b7a3791eba`)
- **Given:** User has a valid invoice record in the ERP system.
- **When:** User opens the dashboard and navigates to the 'Webhooks & Retry Dashboard' section.
- **Then:** The dashboard displays webhook status (Success/Pending/Failed) and charts for recent events.

### AC-2: Enable Retry Logic (`run_id: run_b7a3791eba`)
- **Given:** User has a failed ERP sync event recorded in the audit log.
- **When:** User clicks 'Audit Log toggle' to view retry history.
- **Then:** The user can scroll through the timeline and see the current backoff cap, dead-letter channel, and retention period settings.

### AC-3: Configure Retry Backoff Cap (`run_id: run_b7a3791eba`)
- **Given:** User has a failed ERP sync event with multiple retries.
- **When:** User navigates to the 'Webhooks & Retry Dashboard' and selects 'Retry Configuration'.
- **Then:** The configuration page displays a numeric backoff cap (e.g., 10s, 30s, 60s) and an option to add a dead-letter alert channel.

### AC-4: Set Retention Period (`run_id: run_b7a3791eba`)
- **Given:** User has a failed ERP sync event with multiple retries.
- **When:** User navigates to the 'Webhooks & Retry Dashboard' and selects 'Retention Configuration'.
- **Then:** The configuration page displays a retention period (e.g., 7 days) for raw payloads.

## Implementation Plan (Developer — `run_id: run_b7a3791eba`)
### Frontend
- Create POST /webhooks/invoices endpoint with HMAC-SHA256 validation.
- Implement exponential backoff retry logic in the webhook handler.
- Add dead-letter alert channel configuration for failed events.
- Update dashboard UI to show webhook status, charts, and retry history timeline.

### Backend
- Create PostgreSQL table for invoice records with unique event_id.
- Implement retry logic in the webhook handler using exponential backoff.
- Configure dead-letter alert channel for failed events.
- Update dashboard UI to show webhook status, charts, and retry history timeline.

### Data
- Create table for invoice records with unique event_id.
- Implement retry logic in the webhook handler using exponential backoff.
- Configure dead-letter alert channel for failed events.
- Update dashboard UI to show webhook status, charts, and retry history timeline.

### APIs
- Create POST /webhooks/invoices endpoint with HMAC-SHA256 validation.
- Implement exponential backoff retry logic in the webhook handler.
- Add dead-letter alert channel configuration for failed events.
- Update dashboard UI to show webhook status, charts, and retry history timeline.

### Dependencies
- Existing ERP system API
- PostgreSQL database access

### Risks
- HMAC validation may fail if key is not properly configured.
- Dead-letter alert channel may be unavailable or misconfigured.
- Retention period for raw payloads may expire, causing data loss.

## QA Test Cases
### QA-1 [positive]: Webhook Endpoint Accessible (`run_id: run_b7a3791eba`)
- **Steps:**
  1. User opens the dashboard.
  2. User navigates to 'Webhooks & Retry Dashboard' section.
- **Expected Result:** Dashboard displays webhook status (Success/Pending/Failed) and charts for recent events.

### QA-2 [positive]: Retry History Timeline Visible (`run_id: run_b7a3791eba`)
- **Steps:**
  1. User clicks 'Audit Log toggle' to view retry history.
  2. User scrolls through the timeline.
- **Expected Result:** User can see current backoff cap, dead-letter channel, and retention period settings.

### QA-3 [negative]: Invalid Retry Backoff Cap (`run_id: run_b7a3791eba`)
- **Steps:**
  1. User navigates to 'Webhooks & Retry Dashboard' and selects 'Retry Configuration'.
  2. User enters a backoff cap value (e.g., 10s).
- **Expected Result:** The configuration page displays the entered value but does not validate it against the system's actual retry logic.

### QA-4 [negative]: Dead-letter Alert Channel Missing (`run_id: run_b7a3791eba`)
- **Steps:**
  1. User navigates to 'Webhooks & Retry Dashboard' and selects 'Retry Configuration'.
  2. User does not see an option to add a dead-letter alert channel.
- **Expected Result:** The configuration page is missing the dead-letter alert channel option, violating the requirement for retry backoff logic.

### QA-5 [negative]: Retention Period Expiring (`run_id: run_b7a3791eba`)
- **Steps:**
  1. User navigates to 'Webhooks & Retry Dashboard' and selects 'Retention Configuration'.
  2. User enters a retention period (e.g., 7 days).
- **Expected Result:** The configuration page displays the entered value but does not validate it against the system's actual retention policy.

## Context-Rich Developer Prompt
Generate a comprehensive engineering artifact bundle for the invoice webhook endpoint. The bundle must include user stories detailing goal, benefit, and acceptance criteria; given/when/then scenarios covering webhook access, retry logic configuration, and dashboard visibility; implementation plan with frontend/backend/data/apis dependencies and identified risks; and QA test cases including positive, negative inputs, and expected results.

## Client Progress Update
Draft engineering plan prepared; open requirements and risks flagged for review.

## Release Notes
Draft release notes: scoped items outlined; pending final verification.
