# Career OS — Cross-Document Consistency Gate

## Status

**MANDATORY**

All applicant-facing documents for one application must be generated from the same locked evidence and application strategy.

The CV, cover letter, application email, application-form answers, personal statement, and recruiter messages must tell one factual story.

## Fields compared

At minimum compare:

- candidate name;
- phone;
- email;
- location;
- target role;
- employer;
- job title;
- employer names;
- job titles;
- employment type;
- start/end dates;
- degree titles;
- degree status;
- graduation/completion dates;
- certificates;
- licenses/registration;
- languages;
- quantified achievements;
- clinical/technical duties;
- named projects/programs;
- work authorization where relevant.

## Consistency classes

- EXACT_MATCH
- ACCEPTABLE_ABBREVIATION
- INTENTIONAL_OMISSION
- MATERIAL_MISMATCH
- UNSUPPORTED_CLAIM

## Rule

Omission can be acceptable.

Contradiction is not.

Example:
CV: Bachelor of Midwifery — Benadir University — 2026
Cover letter: Bachelor of Midwifery — Benadir University

This is an omission, not necessarily a contradiction, but if the year is strategically required or the application standard requires full qualification completeness, flag it for correction.

Example:
CV: Volunteer Midwife
Cover letter: Employed Midwife

This is a MATERIAL_MISMATCH.

## Output

```yaml
cross_document_consistency_report:
  application_id:
  evidence_vault_version:
  document_versions: []
  compared_fields: []
  acceptable_omissions: []
  material_mismatches: []
  unsupported_claims: []
  gate_status:
```

## Gate

PASS:
- no material mismatch;
- no unsupported claim;
- required qualification/date fields are complete where mandated.

BLOCKED:
- contradictory date/title/employment type;
- inconsistent metric;
- one document contains unsupported evidence;
- wrong employer or target role;
- contact details differ materially.
