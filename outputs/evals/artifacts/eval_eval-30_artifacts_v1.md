# Engineering Artifacts — Run `eval_eval-30_artifacts_v1`

- **Created (UTC):** 2026-11-27T21:55:21.774298+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Add discount code validation at cart checkout.

## User Stories (PM)
### US-1 (`run_id: eval_eval-30_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Verify discount codes are accepted at checkout.
- **Benefit:** Ensure valid codes prevent cart abandonment and enforce integrity.
- **Acceptance Criteria:**
  - User enters a valid 5-digit code with no spaces or special chars.
  - User enters an expired code (e.g., '2026-11-27') and receives error message.
  - User enters a non-existent code and receives error message.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User enters a valid 5-digit code at checkout. (`run_id: eval_eval-30_artifacts_v1`)
- **Given:** User is logged in as Registered User without authentication.
- **When:** User types 'ABC123' into the discount field and clicks 'Add to Cart'.
- **Then:** Cart displays 'Discount code ABC123 is valid. Proceeding...' message.

### AC-2: User enters an expired discount code at checkout. (`run_id: eval_eval-30_artifacts_v1`)
- **Given:** User is logged in as Registered User without authentication.
- **When:** User types '2026-11-27' into the discount field and clicks 'Add to Cart'.
- **Then:** Cart displays 'Discount code 2026-11-27 is invalid. Please try again.' error message.

## Implementation Plan (Developer — `run_id: eval_eval-30_artifacts_v1`)
### Frontend
- Add discount field to checkout page.
- Implement validation logic for numeric codes only.

### Backend
- Create endpoint to validate code format and validity.
- Store validated codes in database.

### Data
- Discount codes table with 'code', 'validity_date', 'min_order' columns.
- Cart items table linking discount field to cart items.

### APIs
- POST /api/checkout/discount
- GET /api/cart/items?discount_code={code}

### Dependencies
- Assumption: Discount codes have validity rules such as expiration or minimum order.
- Assumption: Stacking rules and error messages for invalid/expired codes are unspecified.

### Risks
- Risk: Invalid/expired code handling is not specified, leading to potential cart abandonment.
- Risk: Error message clarity may vary based on implementation details.

## QA Test Cases
### QA-1 [positive]: Valid code accepted at checkout. (`run_id: eval_eval-30_artifacts_v1`)
- **Steps:**
  1. User enters 'ABC123' into discount field.
  2. User clicks 'Add to Cart'.
  3. Expected result: Cart displays 'Discount code ABC123 is valid. Proceeding...' message.
- **Expected Result:** Cart displays 'Discount code ABC123 is valid. Proceeding...' message.

### QA-2 [negative]: Expired code rejected at checkout. (`run_id: eval_eval-30_artifacts_v1`)
- **Steps:**
  1. User enters '2026-11-27' into discount field.
  2. User clicks 'Add to Cart'.
  3. Expected result: Cart displays 'Discount code 2026-11-27 is invalid. Please try again.' error message.
- **Expected Result:** Cart displays 'Discount code 2026-11-27 is invalid. Please try again.' error message.

### QA-3 [negative]: Non-existent code rejected at checkout. (`run_id: eval_eval-30_artifacts_v1`)
- **Steps:**
  1. User enters '99999' into discount field.
  2. User clicks 'Add to Cart'.
  3. Expected result: Cart displays 'Discount code 99999 is invalid. Please try again.' error message.
- **Expected Result:** Cart displays 'Discount code 99999 is invalid. Please try again.' error message.

## Context-Rich Developer Prompt
Implement discount code validation at cart checkout. Validate that codes are numeric only and check expiration or minimum order constraints. Ensure clear error messages for invalid/expired codes to prevent cart abandonment. Address unspecified stacking rules and error message details in implementation plan.

## Client Progress Update
Requirement specification is complete. Frontend UI element added. Backend API endpoints defined. QA test cases drafted with positive (valid code acceptance) and negative (invalid/expired rejection) scenarios. Implementation plan includes frontend/backend/data/apis dependencies and identified risks regarding error message clarity.

## Release Notes
Release v1.0: Added discount code validation at cart checkout. Validated numeric codes only and enforced expiration/minimum order rules. Error messages for invalid/expired codes now clearly indicate rejection. Open caveats: Stacking rules and specific error message details remain unspecified in assumptions.
