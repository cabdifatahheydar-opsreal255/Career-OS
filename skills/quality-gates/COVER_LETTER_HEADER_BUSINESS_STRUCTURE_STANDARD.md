# Career OS — Cover Letter Header & Business-Letter Structure Standard

## Status

**MANDATORY**. Exceptions require an explicit employer template/instruction or explicit user override recorded with its source and affected rule.

## Core rule

Do not copy the CV identity header onto the top of a cover letter. Do not open with a candidate name, professional title, address/location and contact block. Without a documented explicit exception, this is a release failure even when attractive or readable.

A cover letter should begin as a professional business letter:

1. Date
2. Employer / hiring contact
3. Organization
4. Location when useful
5. Subject line
6. Salutation
7. Evidence-based hook

The candidate's name, phone, email, and professional title must not dominate the opening unless the user or employer explicitly requests that format.

## Contact placement

Preferred options:

- candidate name in the closing/signature;
- phone/email in a discreet footer;
- compact contact line only when required by the employer or user.

Never:
- break an email address across lines;
- place a large CV-style professional title above the letter body by default;
- repeat the CV header merely for visual consistency;
- shrink contact text until it is difficult to read.

## Visual-family rule

The CV and cover letter should still belong to the same application family through:
- font family;
- restrained accent color;
- rules/dividers;
- margin logic;
- typography quality.

They do not need identical top-of-page architecture.

## QA

Inspect the rendered first page, not just extracted text. Record the business-letter order, candidate contact placement, visual result and any explicit exception. Do not invent a hiring contact or postal address to fill a field; use a neutral hiring-team salutation when no name is known. Email/application-form submissions may omit postal fields where the channel or employer requires it, while retaining the evidence-led opening.

Artifact QA must fail the cover letter when:
- the contact block clips or wraps awkwardly;
- the email is broken;
- the opening looks like a second CV instead of a letter;
- essential business-letter fields are missing;
- the header consumes disproportionate page space.

Runtime gate: `cover_letter_layout`. PASS requires a substantive rendered-layout review note and the current artifact fingerprint. A successful PDF export does not constitute a layout PASS. Review again after any letter edit or export.

