# Career OS v5 Execution Layer

Career OS now has a provider-independent command layer.

Run commands with:

```bash
python -m career_os <command> ...
```

The execution layer does two things:

1. enforces common state and prerequisite structure;
2. generates machine-readable task packets that any supported AI can execute.

It intentionally does **not** embed one AI vendor's API.

## Commands

### new-application

```bash
python -m career_os new-application \
  --id youthlink-aux-nurse-2026 \
  --job-title "Auxiliary Nurse (Pharmacy and IYCF)" \
  --employer "YouthLink Somalia"
```

Creates:
`.career-os/applications/<id>/state.json`

### audit-cv

```bash
python -m career_os audit-cv --id <id> --source path/to/cv.pdf
```

Creates a CV-audit execution packet.

### build-cv

```bash
python -m career_os build-cv --id <id> --source evidence.json --vacancy vacancy.json
```

Creates a CV-build packet for the Resume/CV Architect.

### build-cover-letter

```bash
python -m career_os build-cover-letter --id <id> --source evidence.json --vacancy vacancy.json
```

Creates a cover-letter task packet.

### run-ats

```bash
python -m career_os run-ats --id <id> --artifact final-cv.pdf --vacancy vacancy.json
```

Creates an ATS evidence-map packet.

### render-qa

```bash
python -m career_os render-qa --id <id> --artifact final-cv.pdf
```

Creates a rendered-artifact QA packet.

### final-release

```bash
python -m career_os final-release --id <id>
```

Final Release is deterministic: it refuses approval unless every hard gate has PASS status.

### set-gate

AI agents and deterministic checks record gate results with:

```bash
python -m career_os set-gate \
  --id <id> \
  --gate evidence_integrity \
  --status PASS \
  --notes "All candidate claims trace to approved evidence."
```

Allowed statuses:
- PASS
- PASS_WITH_WARNING
- BLOCKED
- NOT_APPLICABLE

### list-commands

```bash
python -m career_os list-commands
```

Prints the provider-independent command contracts.

### status

```bash
python -m career_os status --id <id>
```

Prints the current application state.

## AI execution model

Any AI agent should:

1. run the relevant Career OS command;
2. open the generated packet;
3. read the canonical specialist skill and quality gates referenced by repository onboarding;
4. perform the task;
5. write its result artifact/report outside the repository or in a user-approved workspace;
6. update gate state through a future state-update command.

## Why packets

Packets make execution portable.

Claude, Codex, Copilot, Gemini, Cursor, ChatGPT or another agent can all receive the same packet and operate from the same contracts.

## Privacy

The default workspace `.career-os/` is runtime state and should not be committed.

Real candidate PII belongs in the runtime workspace, not the repository.
