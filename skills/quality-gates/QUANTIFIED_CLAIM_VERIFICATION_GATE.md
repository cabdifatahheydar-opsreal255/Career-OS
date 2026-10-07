# Career OS — Quantified Claim Verification Gate

## Status

**MANDATORY**

Every number in an applicant-facing artifact must have a traceable evidence status.

Examples:
- 100+ deliveries
- 20 patients per day
- 30% improvement
- 5 years
- 12 regions
- 90% compliance

## Quantified Claim Ledger

For every numeric claim record:

```yaml
quantified_claim:
  claim_id:
  statement:
  value:
  unit:
  source_claim_ids: []
  source_location:
  evidence_status:
  confidence:
  user_confirmed:
  safe_to_publish:
  notes:
```

## Publication rule

A quantified claim may appear in final applicant-facing content only when:

- source is traceable; AND
- evidence is VERIFIED or USER_CONFIRMED; AND
- ownership is clear; AND
- the number is not contradicted.

Existing CV text alone does not automatically make a metric VERIFIED.

If the number is useful but not fully confirmed:

`NEEDS_CLARIFICATION`

Then:
- ask the user if material; or
- remove/rewrite without the number.

## Anti-invention rule

Never create an approximate number because an achievement bullet would sound stronger with one.

"No metric" is always better than a fabricated metric.

## Cross-version rule

If Version N+1 introduces a number that did not exist in the approved Evidence Vault or prior verified artifact, the regression gate must flag:

`UNSUPPORTED_NEW_METRIC`

## Gate

PASS:
- every number is traceable and publishable.

BLOCKED:
- any material number lacks verified/user-confirmed support;
- ownership is unclear;
- source conflicts exist;
- a later rewrite invented or altered a metric.
