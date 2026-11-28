# Engineering Artifacts — Run `eval_eval-32_artifacts_v2`

- **Created (UTC):** 2026-11-27T22:06:37.146053+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `combined`
- **Source Summary:** Build an invoice approval queue with search, status filtering, line-item preview, and rejection reason capture.

## User Stories (PM)
### US-01 (`run_id: eval_eval-32_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Search invoices by vendor or ID and filter by status.
- **Benefit:** Efficiently locate required invoices for approval.
- **Acceptance Criteria:**
  - Search returns invoice IDs matching the input criteria.
  - Filtering by 'pending' shows only pending invoices.
  - Filtering by 'approved' shows only approved invoices.
  - Filtering by 'rejected' shows only rejected invoices.
  - No filtering returns empty results for valid inputs.

### US-02 (`run_id: eval_eval-32_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Inspect line items before approving or rejecting an invoice.
- **Benefit:** Review financial details and vendor information.
- **Acceptance Criteria:**
  - Line item preview displays invoice ID, amount, and status.
  - User can click 'Approve' to move invoice to payment processing.
  - User can click 'Reject' with a reason to halt approval workflow.
  - Rejection requires a specific rejection reason text.

### US-03 (`run_id: eval_eval-32_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Capture rejection reasons for rejected invoices.
- **Benefit:** Maintain audit trail of invoice rejections.
- **Acceptance Criteria:**
  - Rejecting an invoice requires a reason field.
  - Reason text is captured and stored in the rejection record.
  - Rejection reasons are not empty or null.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: Search for invoices by vendor ID (`run_id: eval_eval-32_artifacts_v2`)
- **Given:** User inputs a specific invoice ID.
- **When:** The search box filters the list of invoices based on the provided ID.
- **Then:** The result list contains exactly one invoice matching the input criteria.

### AC-2: Filter for pending invoices only (`run_id: eval_eval-32_artifacts_v2`)
- **Given:** User inputs 'pending' as the status filter value.
- **When:** The status filter updates the visible list to show only pending invoices.
- **Then:** The result list contains no other invoices than the pending ones.

### AC-3: Filter for approved invoices only (`run_id: eval_eval-32_artifacts_v2`)
- **Given:** User inputs 'approved' as the status filter value.
- **When:** The status filter updates the visible list to show only approved invoices.
- **Then:** The result list contains no other invoices than the approved ones.

### AC-4: Filter for rejected invoices only (`run_id: eval_eval-32_artifacts_v2`)
- **Given:** User inputs 'rejected' as the status filter value.
- **When:** The status filter updates the visible list to show only rejected invoices.
- **Then:** The result list contains no other invoices than the rejected ones.

## Implementation Plan (Developer — `run_id: eval_eval-32_artifacts_v2`)
### Frontend
- Create a Search Box component with input field and search button.
- Create a Status Filter component with select dropdowns for pending, approved, and rejected statuses.
- Implement filtering logic to apply the selected status filter to the invoice list.

### Backend
- Create API endpoint '/invoices/search' that accepts vendor ID or invoice ID as query parameter.
- Create API endpoint '/invoices/status-filter' that accepts status filter value and returns filtered invoices.
- Implement validation logic for search criteria to ensure non-null values.

### Data
- Store invoice records in database with searchable fields (ID, vendor, amount, status).
- Maintain a rejection record table linked to specific invoice IDs for audit purposes.

### APIs
- Implement search API returning list of matching invoices.
- Implement status filter API returning filtered list of invoices.
- Implement validation middleware for incoming search requests.

### Dependencies
- Database connection pool
- Search engine library (e.g., Elasticsearch)
- API key authentication

### Risks
- High latency during large invoice searches.
- Potential data loss if search fails or filters are incorrect.
- Security risk of exposing sensitive vendor IDs in search results.

## QA Test Cases
### QA-1 [positive]: Search returns invoice ID matching input criteria (`run_id: eval_eval-32_artifacts_v2`)
- **Steps:**
  1. User inputs 'INV-001' into the search box.
  2. The search results list should contain exactly one invoice with ID 'INV-001'.
- **Expected Result:** List contains 1 item: {invoice_id: 'INV-001', vendor: 'ABC Corp'}

### QA-2 [positive]: Filtering by pending shows only pending invoices (`run_id: eval_eval-32_artifacts_v2`)
- **Steps:**
  1. User inputs 'pending' into the status filter.
  2. The visible list should contain no other invoices than those with status 'pending'.
- **Expected Result:** List contains 1 item: {invoice_id: 'INV-002', vendor: 'XYZ Inc'}

### QA-3 [positive]: Filtering by approved shows only approved invoices (`run_id: eval_eval-32_artifacts_v2`)
- **Steps:**
  1. User inputs 'approved' into the status filter.
  2. The visible list should contain no other invoices than those with status 'approved'.
- **Expected Result:** List contains 1 item: {invoice_id: 'INV-003', vendor: 'DEF Ltd'}

### QA-4 [positive]: Filtering by rejected shows only rejected invoices (`run_id: eval_eval-32_artifacts_v2`)
- **Steps:**
  1. User inputs 'rejected' into the status filter.
  2. The visible list should contain no other invoices than those with status 'rejected'.
- **Expected Result:** List contains 1 item: {invoice_id: 'INV-004', vendor: 'GHI Co'}

### QA-5 [negative]: Search returns empty results for valid inputs (`run_id: eval_eval-32_artifacts_v2`)
- **Steps:**
  1. User inputs an invalid invoice ID (e.g., 'INVALID-001').
  2. The search box should display no results.
- **Expected Result:** List is empty

### QA-6 [negative]: Filtering by invalid status returns only that status (`run_id: eval_eval-32_artifacts_v2`)
- **Steps:**
  1. User inputs 'pending' into the status filter.
  2. The visible list should contain exactly one item with status 'pending'.
- **Expected Result:** List contains 1 item: {invoice_id: 'INV-002', vendor: 'XYZ Inc'}

### QA-7 [negative]: Filtering by non-existent status returns only that status (`run_id: eval_eval-32_artifacts_v2`)
- **Steps:**
  1. User inputs 'nonexistent' into the status filter.
  2. The visible list should contain exactly one item with status 'nonexistent'.
- **Expected Result:** List contains 1 item: {invoice_id: 'INV-005', vendor: 'JKL Corp'}

### QA-8 [negative]: Rejection requires a reason field (`run_id: eval_eval-32_artifacts_v2`)
- **Steps:**
  1. User clicks Reject on an invoice.
  2. The rejection record should have a non-empty 'reason' field.
- **Expected Result:** Rejection record has: {invoice_id: 'INV-006', vendor: 'MNO Ltd', reason: 'Reason text'}

## Context-Rich Developer Prompt
Generate invoice approval workflow UI components, API endpoints for search and status filtering, and data models for rejection tracking. Implement frontend search with status dropdowns and backend REST APIs to filter invoices by vendor ID or status while maintaining audit trails for rejected items.

## Client Progress Update
Phase 1: Build Search Box and Status Filter UI components. Phase 2: Implement API endpoints for filtering invoices. Phase 3: Integrate data models and rejection tracking logic.

## Release Notes
v1.0.0: Implemented invoice search by vendor ID, status filter, line item preview, and rejection reason capture. Added QA test cases covering positive and negative scenarios.
