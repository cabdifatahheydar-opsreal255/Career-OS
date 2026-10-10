from __future__ import annotations

from typing import Any, Dict
from .cover_letter import COVER_LETTER_STANDARDS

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
                "Plan an evidence-led first two sentences; generic application announcements fail unless explicitly overridden by employer/user instructions.",
                "Plan business-letter order; no CV candidate name/title/address/contact header without a documented explicit exception.",
            ],
            "release": [
                "Inspect actual first two sentences and trace claims; record cover_letter_hook result with substantive review notes.",
                "Inspect rendered first page; record cover_letter_layout result with substantive review notes.",
                "Only set PASS after review. Packets and successful PDF exports are not review results.",
                "Any edit/export requires fresh reviews bound to the current artifact; final-release requires both PASS.",
            ],
        }
    return packet

