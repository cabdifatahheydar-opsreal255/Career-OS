from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path
from typing import Any, Dict, Optional

from . import french_workflow
from .ats import score_ats
from .compare import compare_text
from .contracts import COMMANDS
from .cover_letter import COVER_LETTER_GATES, fingerprint, invalidate_reviews, review_is_current
from .io_utils import copy_json, extract_text, read_json, write_json
from .packets import make_packet
from .planner import next_action
from .rendering import render_pdf, render_qa_assets
from .scoring import fit_score
from .state import (
    DEFAULT_STATE,
    GATE_STATUSES,
    advance_stage,
    load_state,
    record_event,
    save_state,
    set_gate,
)
from .vacancy import fetch_url

DEFAULT_WORKSPACE = Path(".career-os")


def validate_application_id(application_id: str) -> str:
    """Return a safe single path-component application identifier."""
    if not isinstance(application_id, str) or not re.fullmatch(
        r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", application_id
    ):
        raise ValueError("Invalid application ID.")
    return application_id


def _app_root(workspace: Path, application_id: str) -> Path:
    validate_application_id(application_id)
    workspace_root = workspace.resolve()
    applications_path = workspace_root / "applications"
    if applications_path.is_symlink():
        raise ValueError("Applications directory must not be a symbolic link.")

    applications_root = applications_path.resolve()
    try:
        applications_root.relative_to(workspace_root)
    except ValueError as exc:
        raise ValueError("Applications directory escapes workspace.") from exc

    app_path = applications_root / application_id
    if app_path.is_symlink():
        raise ValueError("Application directory must not be a symbolic link.")
    app_root = app_path.resolve()
    try:
        app_root.relative_to(applications_root)
    except ValueError as exc:
        raise ValueError("Application path escapes applications directory.") from exc
    return app_root


def _state_path(workspace: Path, application_id: str) -> Path:
    return _app_root(workspace, application_id) / "state.json"


def _packet_path(workspace: Path, application_id: str, command: str) -> Path:
    return _app_root(workspace, application_id) / "packets" / f"{command}.json"


def _input_path(workspace: Path, application_id: str, name: str) -> Path:
    return _app_root(workspace, application_id) / "inputs" / name


def _report_path(workspace: Path, application_id: str, name: str) -> Path:
    return _app_root(workspace, application_id) / "reports" / name


def _write_packet(path: Path, packet: dict) -> None:
    write_json(path, packet)


def _load_app(workspace: Path, application_id: str) -> tuple[Path, Dict[str, Any]]:
    state_path = _state_path(workspace, application_id)
    return state_path, load_state(state_path)


def _register_file(
    workspace: Path,
    application_id: str,
    state: Dict[str, Any],
    kind: str,
    source: Path,
) -> Path:
    if not source.exists():
        raise FileNotFoundError(source)
    target_dir = _app_root(workspace, application_id) / "artifacts" / kind
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / source.name
    if source.resolve() != target.resolve():
        shutil.copy2(source, target)
    state.setdefault("artifacts", {})[kind] = str(target)
    record_event(state, "artifact_registered", kind=kind, path=str(target))
    if kind == "cv":
        advance_stage(state, "CV_COMPOSED", "cv_registered")
        if state.get("document_language") == "fr":
            french_workflow.run_checks(workspace, application_id, state)
    elif kind == "cover_letter":
        invalidate_reviews(state)
        advance_stage(state, "COVER_LETTER_COMPOSED", "cover_letter_registered")
    return target


def cmd_new_application(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state = dict(DEFAULT_STATE)
    state["sources"] = {}
    state["artifacts"] = {}
    state["scores"] = {}
    state["gates"] = {}
    state["open_issues"] = []
    state["history"] = [{"event": "application_created", "stage": "INTAKE"}]
    state["application_id"] = args.id
    state["job_title"] = args.job_title
    state["employer"] = args.employer
    state["document_language"] = getattr(args, "language", None)
    path = _state_path(workspace, args.id)
    if path.exists() and not args.force:
        raise SystemExit(f"Application already exists: {path}. Use --force to replace it.")
    save_state(path, state)
    print(path)
    return 0


def _run_task_command(args: argparse.Namespace, command: str) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    inputs = {
        "source": getattr(args, "source", None),
        "vacancy": getattr(args, "vacancy", None),
        "artifact": getattr(args, "artifact", None),
        "notes": getattr(args, "notes", None),
    }
    inputs = {k: v for k, v in inputs.items() if v is not None}
    packet = make_packet(command, state, inputs)
    packet["contract"] = COMMANDS[command]
    path = _packet_path(workspace, args.id, command)
    _write_packet(path, packet)
    record_event(state, "execution_packet_created", command=command, path=str(path))
    state["next_action"] = {"command": command, "packet": str(path)}
    save_state(state_path, state)
    print(path)
    return 0


def cmd_ingest_evidence(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    source = Path(args.source)
    destination = _input_path(workspace, args.id, "evidence.json")
    data = copy_json(source, destination)
    claims = data.get("claims")
    if not isinstance(claims, list):
        raise SystemExit("Evidence bundle must contain a 'claims' array.")
    state.setdefault("sources", {})["evidence"] = str(destination)
    set_gate(state, "evidence_integrity", "NOT_RUN", "Evidence ingested; verification required.")
    advance_stage(state, "EVIDENCE_LOCK", "evidence_ingested")
    save_state(state_path, state)
    print(destination)
    return 0


def cmd_fetch_vacancy(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    result = fetch_url(args.url, timeout=args.timeout)
    text_path = _input_path(workspace, args.id, "vacancy-source.txt")
    meta_path = _input_path(workspace, args.id, "vacancy-source.json")
    text_path.parent.mkdir(parents=True, exist_ok=True)
    text_path.write_text(result["text"], encoding="utf-8")
    write_json(meta_path, {
        "url": result["url"],
        "final_url": result["final_url"],
        "captured_text_path": str(text_path),
    })
    state.setdefault("sources", {})["vacancy_source"] = str(text_path)
    record_event(state, "vacancy_source_fetched", url=args.url, path=str(text_path))

    packet = make_packet(
        "normalize-vacancy",
        state,
        {"source": str(text_path), "url": result["final_url"]},
    )
    packet["contract"] = COMMANDS["normalize-vacancy"]
    packet_path = _packet_path(workspace, args.id, "normalize-vacancy")
    _write_packet(packet_path, packet)
    state["next_action"] = {"command": "normalize-vacancy", "packet": str(packet_path)}
    save_state(state_path, state)
    print(json.dumps({"source": str(text_path), "packet": str(packet_path)}, indent=2))
    return 0


def cmd_ingest_vacancy(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    source = Path(args.source)
    destination = _input_path(workspace, args.id, "vacancy.json")
    data = copy_json(source, destination)
    requirements = data.get("requirements")
    if not isinstance(requirements, list):
        raise SystemExit("Vacancy bundle must contain a 'requirements' array.")
    if not data.get("job_title"):
        data["job_title"] = state.get("job_title")
        write_json(destination, data)
    state.setdefault("sources", {})["vacancy"] = str(destination)
    set_gate(state, "vacancy_reliability", "NOT_RUN", "Vacancy ingested; verification required.")
    advance_stage(state, "VACANCY_LOCK", "vacancy_ingested")
    save_state(state_path, state)
    print(destination)
    return 0


def cmd_score_fit(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    vacancy_path = Path(args.vacancy) if args.vacancy else _input_path(workspace, args.id, "vacancy.json")
    vacancy = read_json(vacancy_path)
    report = fit_score(vacancy)
    path = _report_path(workspace, args.id, "fit.json")
    write_json(path, report)
    state.setdefault("scores", {})["fit"] = report.get("fit_score")
    state.setdefault("sources", {})["fit_report"] = str(path)

    if not report.get("complete"):
        set_gate(state, "fit", "BLOCKED", "Requirement match mapping is incomplete.")
        set_gate(state, "eligibility", "NOT_RUN", "Eligibility cannot be finalized until match mapping is complete.")
        save_state(state_path, state)
        print(json.dumps(report, indent=2))
        return 2

    if report.get("blocking_requirements"):
        set_gate(state, "eligibility", "BLOCKED", "Blocking requirement(s): " + ", ".join(report["blocking_requirements"]))
    else:
        set_gate(state, "eligibility", "PASS", "No requirement is classified as BLOCKING.")
    set_gate(state, "fit", "PASS", f"Deterministic fit score: {report['fit_score']}")
    advance_stage(state, "FIT_ANALYSIS", "fit_scored")
    save_state(state_path, state)
    print(json.dumps(report, indent=2))
    return 0


def cmd_set_positioning(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    source = Path(args.source)
    destination = _input_path(workspace, args.id, "positioning.json")
    data = copy_json(source, destination)
    if not any(k in data for k in ("target_identity", "selected_claim_ids", "document_strategy")):
        raise SystemExit("Positioning JSON needs target_identity, selected_claim_ids, or document_strategy.")
    state.setdefault("sources", {})["positioning"] = str(destination)
    advance_stage(state, "POSITIONING", "positioning_locked")
    save_state(state_path, state)
    print(destination)
    return 0


def cmd_register_artifact(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    if getattr(args, "language", None) == "fr":
        state["document_language"] = "fr"
    target = _register_file(workspace, args.id, state, args.kind, Path(args.path))
    save_state(state_path, state)
    print(target)
    return 0


def cmd_review_french_cv(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    state["document_language"] = "fr"
    result = french_workflow.run_checks(workspace, args.id, state)
    save_state(state_path, state)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 2 if result["status"] == "BLOCKED" else 0


def cmd_run_ats(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)

    artifact_value = args.artifact or state.get("artifacts", {}).get("cv")
    if not artifact_value:
        raise SystemExit("No CV artifact supplied or registered.")
    artifact = Path(artifact_value)
    vacancy_path = Path(args.vacancy) if args.vacancy else _input_path(workspace, args.id, "vacancy.json")
    vacancy = read_json(vacancy_path)
    evidence_path = _input_path(workspace, args.id, "evidence.json")
    evidence = read_json(evidence_path) if evidence_path.exists() else None

    text = extract_text(artifact)
    report = score_ats(text, vacancy, evidence)
    report["artifact"] = str(artifact)
    report["target_score"] = args.target
    report_path = _report_path(workspace, args.id, "ats.json")
    write_json(report_path, report)

    state.setdefault("scores", {})["ats_retrievability"] = report["ats_retrievability_score"]
    state.setdefault("sources", {})["ats_report"] = str(report_path)
    if report["ats_retrievability_score"] >= args.target:
        if evidence is not None and evidence.get("supported_terms") is not None:
            status = "PASS"
            notes = f"Internal ATS retrievability {report['ats_retrievability_score']}/100."
        else:
            status = "PASS_WITH_WARNING"
            notes = "Score met target, but evidence bundle has no supported_terms inventory for unsupported-keyword checking."
    else:
        status = "BLOCKED"
        notes = f"ATS retrievability below target {args.target}."

    set_gate(state, "ats", status, notes)
    advance_stage(state, "ATS_EVIDENCE_MAP", "ats_scored")
    save_state(state_path, state)
    print(json.dumps(report, indent=2))
    return 0 if status == "PASS" else 2


def cmd_compare_versions(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    old = extract_text(Path(args.old))
    new = extract_text(Path(args.new))
    protected = []
    if args.inventory:
        inventory = read_json(Path(args.inventory))
        protected = inventory.get("protected_phrases", inventory.get("must_preserve", []))
        if not isinstance(protected, list):
            raise SystemExit("Inventory must contain protected_phrases or must_preserve as a list.")
    report = compare_text(old, new, protected)
    report["old"] = args.old
    report["new"] = args.new
    path = _report_path(workspace, args.id, "regression.json")
    write_json(path, report)
    set_gate(state, "regression", report["gate_status"], "; ".join(report["warnings"]) or "Regression checks passed.")
    advance_stage(state, "REGRESSION_CHECK", "versions_compared")
    save_state(state_path, state)
    print(json.dumps(report, indent=2))
    return 0 if report["gate_status"] == "PASS" else 2


def cmd_render_pdf(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    output_dir = _app_root(workspace, args.id) / "renders"
    pdf = render_pdf(Path(args.artifact), output_dir)
    state.setdefault("artifacts", {})[args.kind] = str(pdf)
    if args.kind == "cover_letter":
        invalidate_reviews(state)
    if args.kind == "cv" and state.get("document_language") == "fr":
        french_workflow.run_checks(workspace, args.id, state)
    record_event(state, "pdf_rendered", kind=args.kind, path=str(pdf))
    advance_stage(state, "RENDER", "pdf_rendered")
    save_state(state_path, state)
    print(pdf)
    return 0


def cmd_render_qa(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    artifact_value = args.artifact or state.get("artifacts", {}).get(args.kind)
    if not artifact_value:
        raise SystemExit(f"No artifact supplied or registered for kind={args.kind}.")
    pdf = Path(artifact_value)
    if pdf.suffix.lower() != ".pdf":
        raise SystemExit("render-qa requires a PDF artifact. Run render-pdf first.")

    qa_dir = _app_root(workspace, args.id) / "qa" / args.kind
    report = render_qa_assets(pdf, qa_dir)
    try:
        text = extract_text(pdf)
        report["plain_text_extractable"] = len(text.strip()) >= 120
        text_path = qa_dir / "extracted.txt"
        text_path.write_text(text, encoding="utf-8")
        report["extracted_text"] = str(text_path)
    except Exception as exc:
        report["plain_text_extractable"] = False
        report["text_extraction_error"] = str(exc)

    report_path = _report_path(workspace, args.id, f"render-qa-{args.kind}.json")
    write_json(report_path, report)

    machine_ok = report.get("plain_text_extractable") and bool(report.get("rendered_images"))
    if machine_ok:
        status = "PASS_WITH_WARNING"
        notes = "Machine render checks passed; visual inspection of rendered page images is still required."
    else:
        status = "BLOCKED"
        notes = "Machine render checks incomplete or failed."
    set_gate(state, "artifact_qa", status, notes)
    advance_stage(state, "VISUAL_QA", "render_qa_generated")
    save_state(state_path, state)
    print(json.dumps(report, indent=2))
    return 0 if status == "PASS_WITH_WARNING" else 2


def cmd_final_release(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    hard_gates = [
        "evidence_integrity",
        "chronology",
        "eligibility",
        "ats",
        "human_voice",
        "regression",
        "cross_document",
        "artifact_qa",
        "success_gate",
    ]
    missing = [g for g in hard_gates if state.get("gates", {}).get(g, {}).get("status") != "PASS"]
    if state.get("artifacts", {}).get("cover_letter"):
        missing.extend(g for g in COVER_LETTER_GATES if not review_is_current(state, g))
    if state.get("document_language") == "fr" and not french_workflow.review_is_current(state):
        missing.append(french_workflow.GATE)
    if missing:
        set_gate(state, "final_release", "BLOCKED", "Missing PASS: " + ", ".join(missing))
        state["release_status"] = "RELEASE_BLOCKED"
        save_state(state_path, state)
        print(json.dumps({"release": "BLOCKED", "missing": missing}, indent=2))
        return 2
    set_gate(state, "final_release", "PASS", "All hard gates passed")
    state["release_status"] = "RELEASE_APPROVED"
    advance_stage(state, "FINAL_RELEASE", "final_release_passed")
    save_state(state_path, state)
    print(json.dumps({"release": "APPROVED"}, indent=2))
    return 0


def cmd_set_gate(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    if args.status not in GATE_STATUSES:
        raise SystemExit(f"Invalid gate status: {args.status}")
    digest = None
    if args.gate == french_workflow.GATE:
        state["document_language"] = "fr"
        if args.status == "PASS":
            if not (args.notes or "").strip():
                raise SystemExit("French CV PASS requires substantive specialist review notes.")
            report = french_workflow.check_artifact(state)
            if report["status"] == "BLOCKED":
                french_workflow.run_checks(workspace, args.id, state)
                save_state(state_path, state)
                raise SystemExit("French CV has extraction or deterministic errors; correct the artifact before PASS.")
            digest = report["artifact_sha256"]
    if args.gate in COVER_LETTER_GATES and args.status == "PASS":
        if not (args.notes or "").strip():
            raise SystemExit("Cover-letter PASS requires substantive specialist review notes; packet creation is not review.")
        digest = fingerprint(state)
        if digest is None:
            raise SystemExit("Cover-letter PASS requires a registered, existing letter artifact.")
    set_gate(state, args.gate, args.status, args.notes)
    if digest:
        state["gates"][args.gate]["artifact_sha256"] = digest
    if args.gate in COVER_LETTER_GATES or args.gate == french_workflow.GATE:
        set_gate(state, "final_release", "NOT_RUN", "Artifact review updated; run final-release again.")
        state["release_status"] = "NOT_READY"
    record_event(state, "gate_updated", gate=args.gate, status=args.status)
    save_state(state_path, state)
    print(json.dumps({"gate": args.gate, "status": args.status}, indent=2))
    return 0


def cmd_run_application(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path, state = _load_app(workspace, args.id)
    action = next_action(workspace, args.id, state)
    state["next_action"] = action
    record_event(state, "pipeline_planned", next_command=action["command"])
    if args.create_packet and action["command"] in COMMANDS and action["command"] not in {
        "new-application",
        "review-french-cv",
        "ingest-evidence",
        "fetch-vacancy",
        "ingest-vacancy",
        "score-fit",
        "set-positioning",
        "run-ats",
        "compare-versions",
        "render-pdf",
        "render-qa",
        "final-release",
    }:
        packet = make_packet(action["command"], state, {"reason": action["reason"]})
        packet["contract"] = COMMANDS[action["command"]]
        packet_path = _packet_path(workspace, args.id, action["command"])
        _write_packet(packet_path, packet)
        action["packet"] = str(packet_path)
        state["next_action"] = action
    save_state(state_path, state)
    print(json.dumps(action, indent=2))
    return 0


def cmd_list_commands(args: argparse.Namespace) -> int:
    print(json.dumps(COMMANDS, indent=2, ensure_ascii=False))
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    state = load_state(_state_path(Path(args.workspace), args.id))
    print(json.dumps(state, indent=2, ensure_ascii=False))
    return 0


def _add_task_args(s: argparse.ArgumentParser) -> None:
    s.add_argument("--id", required=True)
    s.add_argument("--source")
    s.add_argument("--vacancy")
    s.add_argument("--artifact")
    s.add_argument("--notes")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="career-os", description="Career OS v5 operational execution layer")
    p.add_argument("--workspace", default=str(DEFAULT_WORKSPACE))
    sub = p.add_subparsers(dest="command", required=True)

    n = sub.add_parser("new-application")
    n.add_argument("--id", required=True)
    n.add_argument("--job-title", required=True)
    n.add_argument("--employer", required=True)
    n.add_argument("--force", action="store_true")
    n.add_argument("--language", choices=["fr"])
    n.set_defaults(func=cmd_new_application)

    ie = sub.add_parser("ingest-evidence")
    ie.add_argument("--id", required=True)
    ie.add_argument("--source", required=True)
    ie.set_defaults(func=cmd_ingest_evidence)

    fv = sub.add_parser("fetch-vacancy")
    fv.add_argument("--id", required=True)
    fv.add_argument("--url", required=True)
    fv.add_argument("--timeout", type=int, default=20)
    fv.set_defaults(func=cmd_fetch_vacancy)

    iv = sub.add_parser("ingest-vacancy")
    iv.add_argument("--id", required=True)
    iv.add_argument("--source", required=True)
    iv.set_defaults(func=cmd_ingest_vacancy)

    sf = sub.add_parser("score-fit")
    sf.add_argument("--id", required=True)
    sf.add_argument("--vacancy")
    sf.set_defaults(func=cmd_score_fit)

    sp = sub.add_parser("set-positioning")
    sp.add_argument("--id", required=True)
    sp.add_argument("--source", required=True)
    sp.set_defaults(func=cmd_set_positioning)

    for command in [
        "verify-evidence",
        "audit-cv",
        "build-cv",
        "build-cover-letter",
        "review-cover-letter",
        "review-human-voice",
        "cross-document-check",
        "success-gate",
        "normalize-vacancy",
    ]:
        s = sub.add_parser(command)
        _add_task_args(s)
        s.set_defaults(func=lambda args, cmd=command: _run_task_command(args, cmd))

    ra = sub.add_parser("register-artifact")
    ra.add_argument("--id", required=True)
    ra.add_argument("--kind", required=True, choices=["cv", "cover_letter", "application_email", "other"])
    ra.add_argument("--path", required=True)
    ra.add_argument("--language", choices=["fr"])
    ra.set_defaults(func=cmd_register_artifact)

    fr = sub.add_parser("review-french-cv")
    fr.add_argument("--id", required=True)
    fr.set_defaults(func=cmd_review_french_cv)

    ats = sub.add_parser("run-ats")
    ats.add_argument("--id", required=True)
    ats.add_argument("--artifact")
    ats.add_argument("--vacancy")
    ats.add_argument("--target", type=float, default=80.0)
    ats.set_defaults(func=cmd_run_ats)

    cv = sub.add_parser("compare-versions")
    cv.add_argument("--id", required=True)
    cv.add_argument("--old", required=True)
    cv.add_argument("--new", required=True)
    cv.add_argument("--inventory")
    cv.set_defaults(func=cmd_compare_versions)

    rp = sub.add_parser("render-pdf")
    rp.add_argument("--id", required=True)
    rp.add_argument("--artifact", required=True)
    rp.add_argument("--kind", default="cv", choices=["cv", "cover_letter", "application_email", "other"])
    rp.set_defaults(func=cmd_render_pdf)

    rq = sub.add_parser("render-qa")
    rq.add_argument("--id", required=True)
    rq.add_argument("--artifact")
    rq.add_argument("--kind", default="cv", choices=["cv", "cover_letter", "application_email", "other"])
    rq.set_defaults(func=cmd_render_qa)

    f = sub.add_parser("final-release")
    f.add_argument("--id", required=True)
    f.set_defaults(func=cmd_final_release)

    sg = sub.add_parser("set-gate")
    sg.add_argument("--id", required=True)
    sg.add_argument("--gate", required=True)
    sg.add_argument("--status", required=True)
    sg.add_argument("--notes")
    sg.set_defaults(func=cmd_set_gate)

    run = sub.add_parser("run-application")
    run.add_argument("--id", required=True)
    run.add_argument("--create-packet", action="store_true")
    run.set_defaults(func=cmd_run_application)

    lc = sub.add_parser("list-commands")
    lc.set_defaults(func=cmd_list_commands)

    st = sub.add_parser("status")
    st.add_argument("--id", required=True)
    st.set_defaults(func=cmd_status)
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


