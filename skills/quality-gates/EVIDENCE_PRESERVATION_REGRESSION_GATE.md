# Career OS — Evidence Preservation & Cross-Version Regression Gate

## Status

**MANDATORY**

This gate prevents a later CV, cover letter, profile, or application rewrite from becoming smoother while silently losing stronger verified evidence.

It is activated whenever:
- a candidate-facing artifact is regenerated;
- a substantive Human Voice edit occurs;
- a design/content rewrite changes wording or section architecture;
- Version N+1 is produced from Version N.

---

# 1. Evidence Inventory Snapshot

Before rewriting, create an evidence inventory for the target vacancy.

Each item contains:

- evidence_id
- requirement_id
- statement
- source_claim_ids
- evidence_status
- job_relevance
- criticality
- artifact_locations
- must_preserve
- may_compress
- may_omit
- omission_reason

Example:

| Evidence | Relevance | Preserve? |
|---|---|---|
| MUAC screening | Critical | Yes |
| OTP admission | Critical | Yes |
| OTP follow-up | Critical | Yes |
| Nutrition counselling | High | Yes |
| Complicated-case referrals | High | Yes |
| Patient registers | High | Yes |
| Clinical documentation | High | Yes |
| Mobile-clinic outreach | High | Yes |
| IDP-camp outreach | High | Yes |

---

# 2. Post-Rewrite Evidence Comparison

After rewriting, compare the new artifact against the pre-rewrite inventory.

Classify every item:

- PRESERVED_EXACT
- PRESERVED_REPHRASED
- COMPRESSED_INTENTIONALLY
- MOVED
- LOST_UNINTENTIONALLY
- REMOVED_INTENTIONALLY
- UNSUPPORTED_NEW_CLAIM

Hard failures:

- critical/high evidence becomes LOST_UNINTENTIONALLY;
- a Direct match becomes vague generic wording that no longer proves the requirement;
- a material verified date/qualification disappears without an explicit strategy decision;
- new unsupported evidence appears.

---

# 3. Specificity Protection Rule

Do not replace specific, vacancy-relevant evidence with smoother but weaker generic language.

Bad regression:

Specific source:
"Conducted MUAC and malnutrition screening; supported OTP admission, follow-up and nutrition counselling."

Weaker rewrite:
"Supported patients across nutrition service areas."

The second sentence may sound polished but carries less evidence.

If specificity decreases materially, flag:
`EVIDENCE_REGRESSION`.

---

# 4. Cross-Version Regression Test

For Version N → Version N+1, automatically ask:

1. What did N+1 add?
2. What did N+1 remove?
3. What did N+1 weaken?
4. Was every removal intentional?
5. Did N+1 lose vacancy-critical evidence?
6. Did dates change?
7. Did titles change?
8. Did qualification details change?
9. Did employment type change?
10. Did metrics appear or disappear?
11. Did Direct evidence become Bridge-like or generic?
12. Did the design rewrite alter factual meaning?

Outputs:

```yaml
version_regression_report:
  from_version:
  to_version:
  added_items: []
  removed_items: []
  weakened_items: []
  strengthened_items: []
  unsupported_new_claims: []
  changed_dates: []
  changed_titles: []
  changed_qualifications: []
  changed_metrics: []
  critical_evidence_loss: []
  intentional_removals: []
  gate_status:
```

---

# 5. Design Change Rule

Visual redesign is not allowed to weaken evidence.

A new template may change:
- typography;
- spacing;
- section order;
- visual grouping;
- line wrapping.

A new template may not silently change:
- facts;
- dates;
- evidence specificity;
- achievements;
- requirement coverage;
- employment type;
- qualification status.

---

# 6. Human Voice Rule

Human Voice editing must run this regression check after substantive rewriting.

Natural language improvement is not a valid reason to remove:
- clinical functions;
- technical methods;
- tools;
- scope;
- outcomes;
- context;
- target-population evidence.

---

# 7. Gate

PASS when:
- all critical/high evidence is preserved or intentionally removed with reason;
- no unsupported new claim exists;
- no material date/title/qualification drift exists;
- no Direct evidence was weakened into generic language.

BLOCKED when:
- critical evidence is lost;
- specificity materially regresses;
- unsupported evidence appears;
- material source-backed detail disappears unintentionally.

A blocked result routes to the earliest owning specialist.

# Profile / Summary Regression Check

When a professional summary is rewritten, compare it against the selected evidence inventory.

A rewrite fails when:
- a specific vacancy-relevant function disappears without reason;
- verified setting/population evidence is replaced with generic wording;
- accurate volunteer/placement status disappears;
- qualification status is strengthened;
- the summary becomes a keyword list;
- the new profile duplicates the skills section instead of providing an overview.

A shorter profile is allowed only when the removed details remain represented appropriately elsewhere in the CV and the vacancy-critical evidence is still preserved.

