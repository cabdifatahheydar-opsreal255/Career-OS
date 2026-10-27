# Public-safe edition — not approved or built

## Decision
The private Career OS working repository is **not suitable for direct visibility change**. An eventual public edition should be a separate, reviewed export built from an explicit allowlist, rather than changing the visibility of this working repo.

## Exclude by default
- reference_documents/ and reference_modules/ where redistribution rights have not been cleared;
- templates/cv/source-files/, templates/cv/references/ and binary CV samples with unresolved ownership or personal details;
- candidate profiles, applications, contact details, actual letters, employer correspondence and derived evidence logs;
- tokens, provider credentials and user-specific settings;
- current and historical files that have not passed human privacy and licensing review.

## Proposed steps
1. Prepare a strict allowlist of original source code and documentation.
2. Review third-party rights and sanitize synthetic examples.
3. Perform source and Git-history secret scanning; do not copy existing private history into the export.
4. Run tests against the export in a clean environment; update navigation only to files actually included.
5. Complete manual artifact and GitHub visual reviews.
6. Obtain explicit, separate approval before any new public repository or visibility change.

**Current status:** design proposal only. No export, publication, or licensing clearance performed.
