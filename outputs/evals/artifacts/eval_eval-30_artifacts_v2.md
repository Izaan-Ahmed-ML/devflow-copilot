# Engineering Artifacts — Run `eval_eval-30_artifacts_v2`

- **Created (UTC):** 2026-11-27T21:58:14.521305+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `text_only`
- **Source Summary:** Add discount code validation at cart checkout.

## User Stories (PM)
### US-1 (`run_id: eval_eval-30_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Validate discount codes at checkout to prevent unauthorized transactions.
- **Benefit:** Prevent fraud and ensure checkout security.
- **Acceptance Criteria:**
  - Code must be valid format
  - Code must not expire within 30 days
  - Code must match minimum order value threshold

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User enters discount code at checkout (`run_id: eval_eval-30_artifacts_v2`)
- **Given:** User inputs a valid discount code into the cart form
- **When:** Code is accepted by the system
- **Then:** Checkout proceeds without validation errors

### AC-2: User enters expired discount code at checkout (`run_id: eval_eval-30_artifacts_v2`)
- **Given:** User inputs an invalid or expired discount code into the cart form
- **When:** System rejects input and displays error message
- **Then:** Error message clearly indicates code is invalid

### AC-3: User enters discount code with minimum order value threshold (`run_id: eval_eval-30_artifacts_v2`)
- **Given:** User inputs a discount code that exceeds the minimum order value
- **When:** System rejects input and displays error message
- **Then:** Error message clearly indicates code does not meet minimum order value

## Implementation Plan (Developer — `run_id: eval_eval-30_artifacts_v2`)
### Frontend
- Create checkout page with discount input field
- Implement validation logic for discount codes
- Display error messages for invalid/expired codes

### Backend
- Add endpoint to validate discount code format and validity
- Store validated codes in database
- Return 401 status for rejected inputs

### Data
- _None listed_

### APIs
- POST /api/checkout/discount-code
- GET /api/checkout/discount-codes

### Dependencies
- _None listed_

### Risks
- Potential security breach if validation logic is weak
- Data loss if discount codes are not stored securely

## QA Test Cases
### QA-1 [positive]: Valid Discount Code Accepted (`run_id: eval_eval-30_artifacts_v2`)
- **Steps:**
  1. User enters valid code '20% OFF'
  2. User submits cart with code
- **Expected Result:** Checkout proceeds successfully

### QA-2 [negative]: Expired Discount Code Rejected (`run_id: eval_eval-30_artifacts_v2`)
- **Steps:**
  1. User enters expired code '10/30/2024'
  2. User submits cart with code
- **Expected Result:** Error message displayed: Code is invalid

### QA-3 [negative]: Minimum Order Value Exceeded Rejected (`run_id: eval_eval-30_artifacts_v2`)
- **Steps:**
  1. User enters discount code '10% OFF' with order $500
- **Expected Result:** Error message displayed: Code does not meet minimum order value

## Context-Rich Developer Prompt
Implement checkout validation for discount codes. Ensure valid codes are accepted and expired codes return appropriate error messages.

## Client Progress Update
Validating discount code logic implemented in frontend/backend integration

## Release Notes
Added discount code validation at cart checkout endpoint to prevent unauthorized transactions
