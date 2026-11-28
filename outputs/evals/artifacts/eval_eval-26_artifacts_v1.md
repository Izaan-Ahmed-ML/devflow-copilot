# Engineering Artifacts — Run `eval_eval-26_artifacts_v1`

- **Created (UTC):** 2026-11-27T21:35:13.527796+00:00
- **Model:** `qwen3.5:0.8b`
- **Prompt Version:** `artifacts_v1`
- **Source Input Mode:** `text_only`
- **Source Summary:** Support UTF-8 characters and emojis in project titles and tags.

## User Stories (PM)
### US-1 (`run_id: eval_eval-26_artifacts_v1`)
- **Role:** Registered User
- **Goal:** Create a new project with UTF-8 supported titles and tags.
- **Benefit:** Ensure UI elements render correctly across all supported character sets.
- **Acceptance Criteria:**
  - Project title contains only ASCII characters (0x30-0x7E)
  - Project tag contains only ASCII characters (0x30-0x7E)
  - No emojis or non-ASCII characters appear in UI outputs

## Given / When / Then Criteria (QA & Alignment)
### AC-1: User creates a project with UTF-8 characters (`run_id: eval_eval-26_artifacts_v1`)
- **Given:** Authenticated user accessing the application
- **When:** User inputs 'Hello World' as title and '🎉 Happy Birthday' as tag
- **Then:** Project UI displays UTF-8 encoded text without encoding errors

### AC-2: User creates a project with emojis in titles (`run_id: eval_eval-26_artifacts_v1`)
- **Given:** Authenticated user accessing the application
- **When:** User inputs '🚀 Launch' as title and '💎 Jewel' as tag
- **Then:** Project UI displays UTF-8 encoded text without encoding errors

## Implementation Plan (Developer — `run_id: eval_eval-26_artifacts_v1`)
### Frontend
- Create project form with UTF-8 character support

### Backend
- Implement UTF-8 string validation in API endpoints

### Data
- Store UTF-8 characters in database and API storage

### APIs
- POST /projects: Create project with UTF-8 input

### Dependencies
- Assumed details: Database and API encoding are UTF-8 compatible

### Risks
- Maximum character length and search indexing behavior for emojis are unspecified
- Potential encoding errors if characters exceed allowed limits

## QA Test Cases
### QA-1 [positive]: UTF-8 characters in project titles (`run_id: eval_eval-26_artifacts_v1`)
- **Steps:**
  1. User inputs 'Hello World' as title
  2. User inputs '🎉 Happy Birthday' as tag
- **Expected Result:** Project UI displays UTF-8 encoded text without errors

### QA-2 [negative]: Non-ASCII characters in project tags (`run_id: eval_eval-26_artifacts_v1`)
- **Steps:**
  1. User inputs '🔥 React' as tag
- **Expected Result:** UI displays encoding error or invalid character

### QA-3 [negative]: Unicode characters in project titles (`run_id: eval_eval-26_artifacts_v1`)
- **Steps:**
  1. User inputs '🌍 World' as title
- **Expected Result:** UI displays encoding error or invalid character

## Context-Rich Developer Prompt
Implement UTF-8 string validation and character support for project titles and tags. Ensure frontend UI renders correctly without encoding errors, while backend API endpoints handle input safely. Address the open gap regarding maximum character length and search indexing behavior for emojis to prevent potential index issues.

## Client Progress Update
Requirement specification: Support UTF-8 characters and emojis in project titles and tags. Scope includes creating projects with valid UTF-8 inputs. Open question: Define maximum character length limits and search indexing behavior for emoji support.

## Release Notes
Release v1.0: Added UTF-8 character support to project title and tag UI elements. Implementation plan pending finalization of max length/emoji indexing constraints.
