from __future__ import annotations

from typing import Any, Dict
from .cover_letter import COVER_LETTER_STANDARDS, resolve_cover_letter_styles

def make_packet(command: str, state: Dict[str, Any], inputs: Dict[str, Any]) -> Dict[str, Any]:
    packet = {
        "career_os_version": "5.2.0-draft",
        "command": command,
        "application_id": state.get("application_id"),
        "current_stage": state.get("current_stage"),
        "inputs": inputs,
        "rules": [
            "Read SYSTEM.md",
            "Read docs/V5-SPECIFICATION.md",
            "Read docs/AI-ONBOARDING.md",
            "Read docs/EXECUTION-LAYER.md",
            "Use the earliest owning specialist",
            "Never fabricate candidate evidence",
            "Never hide eligibility gaps",
            "Keep ATS retrievability separate from eligibility",
            "Do not commit candidate PII to the repository by default",
            "Run regression checks after substantive rewrites",
        ],
    }
    if command in {"build-cover-letter", "review-cover-letter", "success-gate"}:
        packet["rules"].extend("Read " + path for path in COVER_LETTER_STANDARDS)
        packet["cover_letter_checks"] = {
            "pre_writing": [
                "Record the loaded repository revision; do not assume an older installed package has current rules.",
                "Record vacancy need/source, strongest VERIFIED/USER_CONFIRMED claim IDs, accurate identity and unresolved eligibility gaps.",
                "Plan each style's opening review unit: first two sentences for evidence_led; introduction plus question 1 for get_job_done. Apply the documented style exception, not a blanket first-two-sentences rule.",
                "Plan business-letter order; no CV candidate name/title/address/contact header without a documented explicit exception.",
            ],
            "release": [
                "Inspect the actual style-specific opening review unit and trace claims; record cover_letter_hook result separately for each variant with substantive review notes.",
                "Inspect rendered first page; record cover_letter_layout result with substantive review notes.",
                "Only set PASS after review. Packets and successful PDF exports are not review results.",
                "Any edit/export requires fresh reviews bound to the current artifact; final-release requires both PASS.",
            ],
        }
    if command == "build-cover-letter":
        packet["cover_letter_styles"] = resolve_cover_letter_styles(inputs.get("cover_letter_style"))
        packet["cover_letter_delivery"] = {
            "separate_complete_letters": True,
            "subject": "standard_role_or_programme_application_subject",
            "get_job_done_numbered_questions": 3,
            "register_only_user_selected_variant": True,
            "university_context": "Adapt to admissions and study goals; never imply employment.",
        }
    return packet


