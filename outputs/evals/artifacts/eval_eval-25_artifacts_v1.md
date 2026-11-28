# Engineering Artifacts — Run `eval_eval-25_artifacts_v1`

- **Created (UTC):** 2026-11-27T21:29:52.053300+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `image_only`
- **Source Summary:** Profile settings screen with avatar upload, display name input, and save button.

## User Stories (PM)
### US-1 (`run_id: eval_eval-25_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Upload profile image, set display name, and save changes.
- **Benefit:** Enables user management of personal information via the UI.
- **Acceptance Criteria:**
  - Avatar picker opens when 'upload' is clicked.
  - Display name input appears after avatar selection.
  - Save button submits profile data successfully.

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User uploads avatar and sets display name. (`run_id: eval_eval-25_artifacts_v1`)
- **Given:** Unauthenticated user session active.
- **When:** Click 'Upload' button, then type 'John Doe' in Display Name Input.
- **Then:** Avatar picker opens; Display Name Input displays 'John Doe'; Save Profile Button is enabled.

### AC-2: User uploads invalid image and sets display name. (`run_id: eval_eval-25_artifacts_v1`)
- **Given:** Unauthenticated user session active.
- **When:** Click 'Upload' button, select invalid image, then type 'Test User'.
- **Then:** Avatar picker opens; Display Name Input displays 'Test User'; Save Profile Button is enabled.

## Implementation Plan (Developer — `run_id: eval_eval-25_artifacts_v1`)
### Frontend
- Avatar Picker component
- Display Name Input component

### Backend
- Profile model update endpoint
- Image upload validation service

### Data
- User profile record in database
- Image file storage path

### APIs
- /api/v1/profiles/save
- /api/v1/profiles/upload-image

### Dependencies
- image_only input mode
- avatar picker UI interaction

### Risks
- Validation rules for display name and image dimensions are unspecified.
- No backend validation implemented yet.

## QA Test Cases
### QA-1 [positive]: Upload valid image and display name. (`run_id: eval_eval-25_artifacts_v1`)
- **Steps:**
  1. Click 'Upload' button to open picker.
  2. Select a valid image file.
  3. Type 'John Doe' in Display Name Input.
- **Expected Result:** Avatar picker opens; Display Name Input displays 'John Doe'; Save Profile Button is enabled.

### QA-2 [negative]: Upload invalid image and display name. (`run_id: eval_eval-25_artifacts_v1`)
- **Steps:**
  1. Click 'Upload' button to open picker.
  2. Select an invalid image file.
  3. Type 'Test User' in Display Name Input.
- **Expected Result:** Avatar picker opens; Display Name Input displays 'Test User'; Save Profile Button is enabled.

## Context-Rich Developer Prompt
Implement profile settings screen with avatar upload, display name input, and save button. Ensure avatar picker opens on click and displays name input appears after selection. Validate image dimensions and ensure backend saves user profile record without implementing validation rules for display name or image size.

## Client Progress Update
Requirement specification for 'Profile settings screen' is defined with UI elements (Avatar Picker, Display Name Input, Save Profile Button). Acceptance criteria require specific interactions between these components. Backend implementation plan includes frontend dependencies and identified risks regarding missing validation rules.

## Release Notes
Release v1 of artifacts_v1 for eval_eval-25_artifacts_v1. Plan to implement frontend UI components and backend API endpoints. Open caveats include unspecified validation rules for display name and image dimensions.
