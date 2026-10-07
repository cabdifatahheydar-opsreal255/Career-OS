from __future__ import annotations

import difflib
from typing import Any, Dict, Iterable, List

from .io_utils import find_dates

def compare_text(old: str, new: str, protected_phrases: Iterable[str] = ()) -> Dict[str, Any]:
    old_lines = [x.strip() for x in old.splitlines() if x.strip()]
    new_lines = [x.strip() for x in new.splitlines() if x.strip()]
    diff = list(difflib.unified_diff(old_lines, new_lines, fromfile="old", tofile="new", lineterm=""))

    lost = [p for p in protected_phrases if p.lower() in old.lower() and p.lower() not in new.lower()]
    old_dates = find_dates(old)
    new_dates = find_dates(new)
    lost_dates = [d for d in old_dates if d not in new_dates]

    removed = [line[1:] for line in diff if line.startswith("-") and not line.startswith("---")]
    added = [line[1:] for line in diff if line.startswith("+") and not line.startswith("+++")]

    status = "PASS"
    warnings: List[str] = []
    if lost:
        status = "BLOCKED"
        warnings.append("Protected evidence phrases were lost.")
    if lost_dates:
        status = "BLOCKED"
        warnings.append("Date information present in the older version disappeared.")
    if not list(protected_phrases) and status == "PASS":
        status = "PASS_WITH_WARNING"
        warnings.append("No protected evidence inventory was supplied.")

    return {
        "gate_status": status,
        "protected_phrases_lost": lost,
        "dates_old": old_dates,
        "dates_new": new_dates,
        "dates_lost": lost_dates,
        "removed_lines": removed,
        "added_lines": added,
        "warnings": warnings,
    }
