# Career OS Schemas

Machine-readable contracts for Career OS state and execution inputs.

## Core schemas

- `application-state.schema.json` — v5.2 runtime application state
- `handoff-packet.schema.json` — specialist handoff
- `correction-request.schema.json` — correction routing
- `evidence-bundle.schema.json` — normalized candidate evidence
- `vacancy-bundle.schema.json` — normalized vacancy requirements and match mapping
- `positioning.schema.json` — role-specific positioning strategy

The runtime schemas are provider-independent. Claude, Codex, Copilot, Gemini, Cursor, ChatGPT or another agent should use the same objects.
