# Regression contract

| ID | Observed source | Failure | Expected behavior | Owner |
|---|---|---|---|---|
| FR-DATE-01 | No-photo PDF, page 1 | 2029 à 2018; 2013 à 2009 | Flag reversed intervals, preserve original dates | Candidate Profile |
| FR-DUP-01 | No-photo PDF, page 1 | Repeated role/employer/date entry | Flag duplicate normalized records; distinct dates stay separate | Candidate Profile |
| FR-TEXT-01 | Multi-design PDF, pages 1–2 | Repeated long profile sentence | Flag repetition after whitespace/case normalization | Human Voice |
| FR-PLACEHOLDER-01 | Multi-design PDF, pages 3–4; simple PDF | Logiciel 01/02 and generic software names | Flag unfinished fields, never replace with invented tools | Evidence / Resume |
| FR-ALIGN-01 | Simple PDF, page 1 | Accounting title with sales/marketing narrative | Require semantic specialist review; explained transition is valid | Positioning |
| FR-SOURCE-01 | Cambridge cover and publication notice | Unofficial translation, UK, 2017 | Preserve translation/market/date limitations | International Market |

Fixtures are sanitized, independently authored fragments representing these failure classes. They are not candidate histories. Include positive controls: valid reversed display order across different roles is not a reversed interval; same employer in two periods is not a duplicate; C++/Excel are not placeholders; a repeated short heading is not a repeated profile; missing dates are review requests, not fabricated corrections.

`role_alignment_review` records a specialist's judgment. The checker does not infer semantic fit from a job-title dictionary. `aligned` and `transition_explained` must only be recorded after checking the actual candidate evidence. No output from this module automatically sets Career OS gates to PASS.
