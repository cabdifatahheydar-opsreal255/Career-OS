from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import Any, Dict, List

def render_pdf(source: Path, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    if source.suffix.lower() == ".pdf":
        target = output_dir / source.name
        if source.resolve() != target.resolve():
            shutil.copy2(source, target)
        return target
    if source.suffix.lower() != ".docx":
        raise ValueError("render-pdf supports DOCX or PDF input")
    libreoffice = shutil.which("libreoffice") or shutil.which("soffice")
    if not libreoffice:
        raise RuntimeError("DOCX rendering requires LibreOffice/soffice in PATH.")
    proc = subprocess.run(
        [libreoffice, "--headless", "--convert-to", "pdf", "--outdir", str(output_dir), str(source)],
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or proc.stdout.strip() or "LibreOffice conversion failed")
    target = output_dir / f"{source.stem}.pdf"
    if not target.exists():
        raise RuntimeError(f"Expected rendered PDF not found: {target}")
    return target

def render_qa_assets(pdf: Path, output_dir: Path) -> Dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    report: Dict[str, Any] = {
        "pdf": str(pdf),
        "pages": None,
        "rendered_images": [],
        "visual_inspection_required": True,
        "tools": {},
    }
    pdfinfo = shutil.which("pdfinfo")
    if pdfinfo:
        proc = subprocess.run([pdfinfo, str(pdf)], text=True, capture_output=True, check=False)
        report["tools"]["pdfinfo"] = True
        if proc.returncode == 0:
            for line in proc.stdout.splitlines():
                if line.startswith("Pages:"):
                    try:
                        report["pages"] = int(line.split(":", 1)[1].strip())
                    except ValueError:
                        pass
    else:
        report["tools"]["pdfinfo"] = False

    pdftoppm = shutil.which("pdftoppm")
    if pdftoppm:
        prefix = output_dir / "page"
        proc = subprocess.run(
            [pdftoppm, "-png", "-r", "150", str(pdf), str(prefix)],
            text=True,
            capture_output=True,
            check=False,
        )
        report["tools"]["pdftoppm"] = True
        if proc.returncode == 0:
            report["rendered_images"] = [str(p) for p in sorted(output_dir.glob("page-*.png"))]
    else:
        report["tools"]["pdftoppm"] = False
    return report
