# Engineering Artifacts — Run `eval_eval-26_artifacts_v2`

- **Created (UTC):** 2026-11-28T15:33:51.774262+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v2`
- **Source Input Mode:** `text_only`
- **Source Summary:** Support UTF-8 characters and emojis in project titles and tags.

## User Stories (PM)
### US-1 (`run_id: eval_eval-26_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Create a new project and assign it to an existing team member.
- **Benefit:** Enable seamless onboarding for new team members.
- **Acceptance Criteria:**
  - Project title contains only alphanumeric characters, spaces, hyphens, underscores, and periods (no emojis or special chars)
  - Team name is assigned via the 'assign_team' API endpoint
  - Project ID is generated automatically by the system

### US-2 (`run_id: eval_eval-26_artifacts_v2`)
- **Role:** Registered User
- **Goal:** View project details, team assignments, and recent activity.
- **Benefit:** Provide real-time visibility into project status.
- **Acceptance Criteria:**
  - Project title is displayed in the project card with UTF-8 encoding
  - Team name appears in the 'Team' section of the dashboard
  - Assignments are visible within the last 30 days

### US-3 (`run_id: eval_eval-26_artifacts_v2`)
- **Role:** Registered User
- **Goal:** Create a new project and assign it to an existing team member.
- **Benefit:** Enable seamless onboarding for new team members.
- **Acceptance Criteria:**
  - Project title contains only alphanumeric characters, spaces, hyphens, underscores, and periods (no emojis or special chars)
  - Team name is assigned via the 'assign_team' API endpoint
  - Project ID is generated automatically by the system

## Given / When / Then Criteria (QA & Alignment)
### AC-1: Create a new project and assign it to an existing team member. (`run_id: eval_eval-26_artifacts_v2`)
- **Given:** The user is logged in as a Registered User with access to the API endpoints.
- **When:** The user clicks the 'New Project' button on the dashboard.
- **Then:** A project card appears with a title containing only alphanumeric characters, spaces, hyphens, underscores, and periods (no emojis or special chars), and an assigned team name.

### AC-2: View project details, team assignments, and recent activity. (`run_id: eval_eval-26_artifacts_v2`)
- **Given:** The user is logged in as a Registered User with access to the API endpoints.
- **When:** The user navigates to the 'Projects' section of the dashboard.
- **Then:** A list of projects displays with their titles (UTF-8 encoded), team names, and assignment dates.

## Implementation Plan (Developer — `run_id: eval_eval-26_artifacts_v2`)
### Frontend
- Implement project creation form with UTF-8 character support for title and tags
- Add emoji support to UI elements using Unicode characters

### Backend
- Create API endpoint 'POST /projects' to handle new project creation
- Implement 'assign_team' endpoint to update team assignments

### Data
- Store UTF-8 encoded project titles in database tables
- Index emoji characters for search functionality

### APIs
- Ensure API responses include UTF-8 encoding headers
- Validate input characters against allowed set (alphanumeric, spaces, hyphens, underscores, periods)

### Dependencies
- To be clarified/defined for dependencies during implementation.

### Risks
- Emoji character length limit may cause UI truncation on mobile devices

## QA Test Cases
### QA-1 [positive]: New Project Creation with Valid UTF-8 Title (`run_id: eval_eval-26_artifacts_v2`)
- **Steps:**
  1. User logs in as Registered User
  2. User clicks 'New Project' button
  3. Project title is created with only alphanumeric characters, spaces, hyphens, underscores, and periods (no emojis or special chars)
  4. Team name is assigned via the API endpoint
  5. Project ID is generated automatically by the system
- **Expected Result:** A project card appears with a title containing only allowed characters, team name, and project ID.

### QA-2 [negative]: Invalid UTF-8 Title in Project Creation (`run_id: eval_eval-26_artifacts_v2`)
- **Steps:**
  1. User logs in as Registered User
  2. User clicks 'New Project' button
  3. Project title contains an emoji character (e.g., 🎉)
  4. Team name is assigned via the API endpoint
  5. Project ID is generated automatically by the system
- **Expected Result:** The project creation fails with a validation error indicating invalid UTF-8 characters.

### QA-3 [negative]: Emoji in Team Name (`run_id: eval_eval-26_artifacts_v2`)
- **Steps:**
  1. User logs in as Registered User
  2. User clicks 'New Project' button
  3. Team name contains an emoji character (e.g., 🤝)
  4. Project ID is generated automatically by the system
- **Expected Result:** The project creation fails with a validation error indicating invalid UTF-8 characters.

## Context-Rich Developer Prompt
Generate a concise engineering artifact bundle for the normalized requirement context. Ensure all JSON fields are valid and strictly follow the schema constraints, grounding outputs in observed facts and assumed details without inventing unstated APIs or SLAs.

## Client Progress Update
Draft release notes indicating this is a planned feature with current UI support for UTF-8 characters and emojis.

## Release Notes
Release notes draft: Support for UTF-8 characters and emojis in project titles and tags. Implementation plan includes frontend, backend, data, apis, and risk analysis.
