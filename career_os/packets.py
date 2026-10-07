from __future__ import annotations

from typing import Any, Dict

def make_packet(command: str, state: Dict[str, Any], inputs: Dict[str, Any]) -> Dict[str, Any]:
    return {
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
