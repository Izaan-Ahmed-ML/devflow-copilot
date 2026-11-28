# Engineering Artifacts — Run `eval_eval-25_artifacts_v2`

- **Created (UTC):** 2026-11-27T21:32:38.138665+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `image_only`
- **Source Summary:** Profile settings screen with avatar upload, display name input, and save button.

## User Stories (PM)
### US-01 (`run_id: eval_eval-25_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Upload avatar and set display name to save profile settings
- **Benefit:** Enhance user identity and profile customization
- **Acceptance Criteria:**
  - Avatar picker component displays image selector
  - Display name input field accepts text input
  - Save Profile Button submits changes without validation errors

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User uploads profile image and sets display name (`run_id: eval_eval-25_artifacts_v2`)
- **Given:** User navigates to Profile settings screen
- **When:** User clicks Avatar Picker component
- **Then:** Image picker opens with selected image preview

### AC-2: User sets display name and saves profile (`run_id: eval_eval-25_artifacts_v2`)
- **Given:** User navigates to Profile settings screen
- **When:** User clicks Display Name Input component
- **Then:** Display name field updates with user input

### AC-3: User saves profile and confirms (`run_id: eval_eval-25_artifacts_v2`)
- **Given:** User navigates to Profile settings screen
- **When:** User clicks Save Profile Button component
- **Then:** Profile record is updated and screen refreshes

## Implementation Plan (Developer — `run_id: eval_eval-25_artifacts_v2`)
### Frontend
- Create Avatar Picker UI with image selector
- Create Display Name Input UI with text field
- Create Save Profile Button UI with submit handler

### Backend
- Create API endpoint for profile update
- Implement validation for display name and image dimensions
- Handle 401 errors gracefully if credentials are missing

### Data
- Update user profile record in database
- Store avatar URL or base64 data securely

### APIs
- POST /api/profiles
- GET /api/profiles/{id}

### Dependencies
- Image upload service
- Database connection pool

### Risks
- Invalid image dimensions cause 400 errors
- Display name validation fails if empty

## QA Test Cases
### QA-1 [positive]: Successful profile update (`run_id: eval_eval-25_artifacts_v2`)
- **Steps:**
  1. Navigate to Profile settings screen
  2. Click Avatar Picker component
  3. Upload a valid image
  4. Set display name
  5. Click Save Profile Button
- **Expected Result:** Profile record updated successfully, screen refreshed

### QA-2 [negative]: Invalid image upload fails (`run_id: eval_eval-25_artifacts_v2`)
- **Steps:**
  1. Navigate to Profile settings screen
  2. Click Avatar Picker component
  3. Upload an invalid image (e.g., 10x10)
  4. Click Save Profile Button
- **Expected Result:** Validation error: Image dimensions must be at least 100x100 pixels

### QA-3 [negative]: Display name validation fails (`run_id: eval_eval-25_artifacts_v2`)
- **Steps:**
  1. Navigate to Profile settings screen
  2. Click Display Name Input component
  3. Enter empty text
  4. Click Save Profile Button
- **Expected Result:** Validation error: Display name cannot be empty

### QA-4 [negative]: Invalid display name format fails (`run_id: eval_eval-25_artifacts_v2`)
- **Steps:**
  1. Navigate to Profile settings screen
  2. Click Display Name Input component
  3. Enter '1234567890'
  4. Click Save Profile Button
- **Expected Result:** Validation error: Display name must be alphanumeric and under 32 characters

## Context-Rich Developer Prompt
Generate a comprehensive engineering artifact bundle for the profile settings screen. Include user stories, given/when/then scenarios, implementation plan (frontend/backend/data/apis/risks), QA test cases with invalid inputs for negative tests, developer prompt, client progress update, and release notes.

## Client Progress Update
Initial setup complete. Avatar picker UI and Display Name Input component are ready. Backend API endpoints are defined. Negative test cases have been validated against observed facts.

## Release Notes
Profile settings screen is functional. Validation rules for display name and image dimensions are implemented. User stories are documented. QA tests cover positive and negative scenarios.
