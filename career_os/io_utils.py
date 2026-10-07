from __future__ import annotations

import json
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any, Dict, Iterable, List

def read_json(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict):
        raise ValueError(f"Expected JSON object in {path}")
    return data

def write_json(path: Path, data: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

def copy_json(source: Path, destination: Path) -> Dict[str, Any]:
    data = read_json(source)
    write_json(destination, data)
    return data

def extract_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix in {".txt", ".md", ".rst", ".csv"}:
        return path.read_text(encoding="utf-8", errors="replace")
    if suffix == ".json":
        data = read_json(path)
        return json.dumps(data, ensure_ascii=False, indent=2)
    if suffix == ".docx":
        return _extract_docx(path)
    if suffix == ".pdf":
        return _extract_pdf(path)
    raise ValueError(f"Unsupported text-extraction format: {path.suffix}")

def _extract_docx(path: Path) -> str:
    parts: List[str] = []
    with zipfile.ZipFile(path) as zf:
        names = [
            "word/document.xml",
            "word/header1.xml",
            "word/header2.xml",
            "word/footer1.xml",
            "word/footer2.xml",
        ]
        for name in names:
            if name not in zf.namelist():
                continue
            root = ET.fromstring(zf.read(name))
            for node in root.iter():
                if node.tag.endswith("}t") and node.text:
                    parts.append(node.text)
                elif node.tag.endswith("}p"):
                    parts.append("\n")
    text = " ".join(parts)
    return re.sub(r"[ \t]+", " ", text).replace(" \n ", "\n").strip()

def _extract_pdf(path: Path) -> str:
    tool = shutil.which("pdftotext")
    if not tool:
        raise RuntimeError(
            "PDF extraction requires the 'pdftotext' executable. "
            "Install Poppler or provide DOCX/TXT/MD input."
        )
    proc = subprocess.run(
        [tool, "-layout", str(path), "-"],
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or "pdftotext failed")
    return proc.stdout

def normalized_tokens(text: str) -> List[str]:
    return re.findall(r"[a-z0-9][a-z0-9+/#.-]*", text.lower())

def contains_term(text: str, term: str) -> bool:
    return term.lower().strip() in text.lower()

def find_dates(text: str) -> List[str]:
    patterns = [
        r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\s+\d{4}\b",
        r"\b(?:19|20)\d{2}\s*[-–—]\s*(?:19|20)\d{2}\b",
        r"\b(?:19|20)\d{2}\b",
    ]
    found: List[str] = []
    for pattern in patterns:
        found.extend(re.findall(pattern, text, flags=re.IGNORECASE))
    return sorted(set(found))
