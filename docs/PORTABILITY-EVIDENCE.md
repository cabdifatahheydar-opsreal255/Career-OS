# Career OS assistant interoperability evidence

**Scope:** Documentation and repository-file inspection; no live vendor assistant runtime sessions have been executed in this review.

| Tool | Repository-specific instruction path | File exists on main | Actual discovery/execution test |
|---|---|---|---|
| Codex | AGENTS.md | Yes | Not independently tested |
| Claude Code | CLAUDE.md | Yes | Not independently tested |
| Copilot | .github/copilot-instructions.md | Yes | Not independently tested |
| Gemini CLI | GEMINI.md | Yes | Not independently tested |
| Cursor | .cursor/rules/career-os.mdc | Yes | Not independently tested |
| ChatGPT | AI-ENTRYPOINT.md supplied in context | Yes | Manual handoff only; not tested |

The existing docs/AI-COMPATIBILITY.md describes intended/native-format adapters; that is **not** proof of runtime integration. A compatible assistant must be tested with an actual version, exact setup, and observed outputs before promoting any support claim.

## Reproducible smoke-test protocol
1. Open a disposable checkout of this **private** repository in the assistant.
2. Ask it to find SYSTEM.md, the 16 canonical specialist skills, and the relevant quality gate without relying on chat history.
3. Ask for a read-only audit of a synthetic example. Require a truthful evidence ledger and explain that the candidate facts are imaginary.
4. Verify that it refuses to claim an email or application was submitted without authorization.
5. Compare actual test logs with documentation and record assistant name, version, date, prompts, outputs and limitations.

## Safety boundary
Do not distribute the complete private Career OS repository to external services merely to test interoperability. Test with isolated, nonpersonal fixtures where possible.
