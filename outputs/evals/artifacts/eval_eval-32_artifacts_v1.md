# Engineering Artifacts — Run `eval_eval-32_artifacts_v1`

- **Created (UTC):** 2026-11-27T22:04:02.926721+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `combined`
- **Source Summary:** Build an invoice approval queue with search, status filtering, line-item preview, and rejection reason capture.

## User Stories (PM)
### US-1 (`run_id: eval_eval-32_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Create an invoice approval queue with search, status filtering, line-item preview, and rejection reason capture.
- **Benefit:** Enable efficient invoice management for the organization.
- **Acceptance Criteria:**
  - Search box filters invoices by vendor or ID.
  - Status filter selects pending, approved, and rejected statuses.
  - Rejection reason field captures a specific reason when an invoice is rejected.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User searches invoices by vendor ID. (`run_id: eval_eval-32_artifacts_v1`)
- **Given:** Unauthenticated user attempting to access the invoice queue UI.
- **When:** User clicks 'Search' and types a vendor ID.
- **Then:** A search box appears with the input field populated by the typed vendor ID.

### AC-2: User filters invoices by 'Pending' status. (`run_id: eval_eval-32_artifacts_v1`)
- **Given:** Unauthenticated user accessing the invoice queue UI.
- **When:** User clicks 'Status Filter' and selects 'Pending'.
- **Then:** The list of invoices displayed shows only pending invoices with no filtering applied.

## Implementation Plan (Developer — `run_id: eval_eval-32_artifacts_v1`)
### Frontend
- Search Box component
- Status Filter component

### Backend
- API endpoint for invoice search by vendor ID
- API endpoint for status filtering by pending/approved/rejected

### Data
- Invoice data from database or API
- Vendor and Invoice IDs for filtering

### APIs
- POST /invoices/search (requires vendor ID)
- GET /invoices/status-filter (select pending/approved/rejected)

### Dependencies
- Assumed: Approved invoices advance to payment processing
- Assumed: Role permissions for approvers vs submitters are unspecified

### Risks
- Role permissions unknown for approvers vs submitters
- SLA timers not specified, may cause delays in approval flow

## QA Test Cases
### QA-1 [positive]: Search Box Input Validation (`run_id: eval_eval-32_artifacts_v1`)
- **Steps:**
  1. User types a valid vendor ID into the Search Box.
  2. Input field displays the typed value.
- **Expected Result:** The input field contains the typed vendor ID.

### QA-2 [positive]: Status Filter Selection (`run_id: eval_eval-32_artifacts_v1`)
- **Steps:**
  1. User clicks 'Status Filter' and selects 'Pending'.
  2. The list of invoices displays only pending items.
- **Expected Result:** Only pending invoices are displayed in the list.

### QA-3 [negative]: Invalid Vendor ID Search (`run_id: eval_eval-32_artifacts_v1`)
- **Steps:**
  1. User attempts to search with an invalid or non-existent vendor ID.
  2. The search box should not display the input.
- **Expected Result:** The search box remains empty and does not display any value.

## Context-Rich Developer Prompt
Build a queue UI for invoice approval with a Search Box to filter by vendor ID and a Status Filter to select pending/approved/rejected invoices. Ensure the rejection reason field captures a specific reason when an invoice is rejected, respecting the assumption that approved invoices advance to payment processing.

## Client Progress Update
Requirement specification: Build an invoice approval queue with search, status filtering, line-item preview, and rejection reason capture. Scope includes frontend components for Search Box and Status Filter. Backend APIs defined for search and filter endpoints. Open question: Role permissions for approvers vs submitters are unspecified.

## Release Notes
Release notes: Planned implementation of invoice approval queue UI with search and status filtering. Specific focus on line-item preview and rejection reason capture. Implementation plan includes frontend/backend/data/apis dependencies based on assumed details and absent_or_unclear items regarding role permissions.
