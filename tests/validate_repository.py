from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_ROOT = [
    "README.md",
    "SYSTEM.md",
    "AGENTS.md",
    "CHANGELOG.md",
    "SECURITY.md",
    "PRIVACY.md",
    "CONTRIBUTING.md",
    "ROADMAP.md",
]

REQUIRED_DOCS = [
    "docs/ARCHITECTURE.md",
    "docs/WORKFLOW.md",
    "docs/QUALITY-GATES.md",
    "docs/DATA-MODEL.md",
    "docs/SCORING.md",
    "docs/CV-DESIGN-SYSTEM.md",
    "docs/INTERNATIONAL-LOCALIZATION.md",
    "docs/SOURCE-GOVERNANCE.md",
    "docs/RELEASE-CHECKLIST.md",
    "docs/CV-COVER-LETTER-PRODUCTION-STANDARD.md",
    "docs/CONTENT-INTEGRITY.md",
    "docs/PROFESSIONAL-PROFILE-SUMMARY-STANDARD.md",
    "docs/V5-SPECIFICATION.md",
]

SKILLS = [
    "career-os",
    "evidence-investigator",
    "candidate-profile",
    "vacancy-intelligence",
    "fit-gap",
    "positioning",
    "international-market",
    "resume-cv",
    "application-writing",
    "ats",
    "human-voice",
    "red-team",
    "correction-router",
    "artifact-qa",
    "submission",
    "interview-learning",
    "final-release",
]

def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)

for rel in REQUIRED_ROOT + REQUIRED_DOCS:
    if not (ROOT / rel).is_file():
        fail(f"missing required file: {rel}")

for skill in SKILLS:
    rel = Path("skills") / skill / "SKILL.md"
    if not (ROOT / rel).is_file():
        fail(f"missing canonical skill: {rel}")

production_standard = ROOT / "skills/quality-gates/CV_COVER_LETTER_PRODUCTION_STANDARD.md"
if not production_standard.is_file():
    fail("missing mandatory CV/Cover Letter production standard")

agents = [
    p for p in (ROOT / "agents").glob("*.md")
    if p.name != "README.md"
]
if len(agents) != 16:
    fail(f"expected 16 agent profiles, found {len(agents)}")

for rel in [
    "schema/application-state.schema.json",
    "schema/handoff-packet.schema.json",
    "schema/correction-request.schema.json",
]:
    path = ROOT / rel
    if not path.is_file():
        fail(f"missing schema: {rel}")
    with path.open(encoding="utf-8") as fh:
        json.load(fh)

readme = (ROOT / "README.md").read_text(encoding="utf-8")
for token in [
    "Truth → Evidence",
    "16 specialist",
    "Artifact QA",
    "Submission",
    "CV design system",
]:
    if token.lower() not in readme.lower():
        fail(f"README missing expected system concept: {token}")

print("Career OS repository structure: PASS")


for rel in [
    "skills/quality-gates/EVIDENCE_PRESERVATION_REGRESSION_GATE.md",
    "skills/quality-gates/QUANTIFIED_CLAIM_VERIFICATION_GATE.md",
    "skills/quality-gates/CROSS_DOCUMENT_CONSISTENCY_GATE.md",
]:
    if not (ROOT / rel).is_file():
        fail(f"missing mandatory content-integrity gate: {rel}")


if not (ROOT / "skills/quality-gates/PROFESSIONAL_PROFILE_SUMMARY_STANDARD.md").is_file():
    fail("missing mandatory professional profile/summary standard")


if not (ROOT / "skills/quality-gates/V5_COMPOSITION_STANDARD.md").is_file():
    fail("missing Career OS v5 composition standard")


for rel in [
    "AI-ENTRYPOINT.md",
    "CLAUDE.md",
    "GEMINI.md",
    "docs/AI-ONBOARDING.md",
    "docs/AI-COMPATIBILITY.md",
    ".github/copilot-instructions.md",
    ".github/instructions/career-os.instructions.md",
    ".github/prompts/career-os-change.prompt.md",
    ".cursor/rules/career-os.mdc",
]:
    if not (ROOT / rel).is_file():
        fail(f"missing AI interoperability entry point: {rel}")


for rel in [
    "career_os/__init__.py",
    "career_os/__main__.py",
    "career_os/cli.py",
    "career_os/state.py",
    "career_os/contracts.py",
    "career_os/packets.py",
    "docs/EXECUTION-LAYER.md",
    "tests/test_execution_layer.py",
]:
    if not (ROOT / rel).is_file():
        fail(f"missing execution-layer file: {rel}")


for rel in [
    "career_os/io_utils.py",
    "career_os/scoring.py",
    "career_os/ats.py",
    "career_os/compare.py",
    "career_os/vacancy.py",
    "career_os/rendering.py",
    "career_os/planner.py",
    "career_os/cover_letter.py",
]:
    if not (ROOT / rel).is_file():
        fail(f"missing operational-pipeline module: {rel}")

for rel in [
    "skills/quality-gates/COVER_LETTER_OPENING_HOOK_STANDARD.md",
    "skills/quality-gates/COVER_LETTER_HEADER_BUSINESS_STRUCTURE_STANDARD.md",
    "tests/test_cover_letter_gates.py",
]:
    if not (ROOT / rel).is_file():
        fail(f"missing mandatory cover-letter review file: {rel}")


for rel in [
    "schema/evidence-bundle.schema.json",
    "schema/vacancy-bundle.schema.json",
    "schema/positioning.schema.json",
]:
    path = ROOT / rel
    if not path.is_file():
        fail(f"missing operational schema: {rel}")
    with path.open(encoding="utf-8") as fh:
        json.load(fh)

