# Career OS Data Model

## Evidence Claim

Fields:
- claim_id
- claim
- claim_type
- source
- source_location
- status
- confidence
- ownership
- date_range
- organization
- role_or_project
- skills
- target_domains
- metric_status
- sensitivity
- notes
- last_verified

## Ownership

- SOLE
- PRIMARY
- SHARED
- SUPPORTING
- OBSERVED
- UNKNOWN

## Candidate Profile

Contains:
- professional identities
- target roles
- employment
- education
- certifications/licenses
- projects
- skills
- languages
- publications
- awards
- volunteering
- work authorization
- preferences
- verified contacts
- evidence claims
- contradictions

## Vacancy Snapshot

Contains:
- employer
- job title
- location
- country
- language
- source URL
- publication date
- deadline
- employment type
- work model
- salary when stated
- application method
- application email where relevant
- required documents
- subject format
- responsibilities
- mandatory requirements
- preferred requirements
- legal/logistical requirements
- keywords
- employer context
- timestamp

## Requirement Object

Contains:
- normalized requirement
- type
- importance
- source
- candidate evidence
- match class
- evidence strength
- gap severity
- ATS terms

## Application Strategy

Contains:
- target market
- positioning
- differentiator
- selected evidence
- bridges
- gaps
- resume strategy
- page strategy
- section order
- language
- cover-letter strategy
- ATS strategy
- risk notes

## Handoff Packet

Contains:
- handoff_id
- application_id
- from_skill
- to_skill
- source_versions
- stage_completed
- gate_status
- outputs
- assumptions
- unresolved_issues
- locked_fields
- mutable_fields
- downstream_ready
- next_action

## Correction Request

Contains:
- correction_id
- detected_by
- responsible_skill
- issue_type
- severity
- affected_artifacts
- affected_claims
- description
- evidence
- requested_action
- return_to
- blocks_pipeline
- status
