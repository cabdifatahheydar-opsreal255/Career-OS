from __future__ import annotations

import argparse
import json
from pathlib import Path

from .contracts import COMMANDS
from .packets import make_packet
from .state import DEFAULT_STATE, advance_stage, load_state, save_state, set_gate

DEFAULT_WORKSPACE = Path(".career-os")

def _state_path(workspace: Path, application_id: str) -> Path:
    return workspace / "applications" / application_id / "state.json"

def _packet_path(workspace: Path, application_id: str, command: str) -> Path:
    return workspace / "applications" / application_id / "packets" / f"{command}.json"

def _write_packet(path: Path, packet: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(packet, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

def cmd_new_application(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state = dict(DEFAULT_STATE)
    state["application_id"] = args.id
    state["job_title"] = args.job_title
    state["employer"] = args.employer
    state["history"] = [{"event": "application_created", "stage": "INTAKE"}]
    path = _state_path(workspace, args.id)
    if path.exists() and not args.force:
        raise SystemExit(f"Application already exists: {path}. Use --force to replace it.")
    save_state(path, state)
    print(path)
    return 0

def _run_task_command(args: argparse.Namespace, command: str) -> int:
    workspace = Path(args.workspace)
    state_path = _state_path(workspace, args.id)
    state = load_state(state_path)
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
    advance_stage(state, COMMANDS[command]["next_stage"], f"{command}_packet_created")
    save_state(state_path, state)
    print(path)
    return 0

def cmd_final_release(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path = _state_path(workspace, args.id)
    state = load_state(state_path)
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
    if missing:
        set_gate(state, "final_release", "BLOCKED", "Missing PASS: " + ", ".join(missing))
        save_state(state_path, state)
        print(json.dumps({"release": "BLOCKED", "missing": missing}, indent=2))
        return 2
    set_gate(state, "final_release", "PASS", "All hard gates passed")
    advance_stage(state, "FINAL_RELEASE", "final_release_passed")
    save_state(state_path, state)
    print(json.dumps({"release": "APPROVED"}, indent=2))
    return 0

def cmd_set_gate(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace)
    state_path = _state_path(workspace, args.id)
    state = load_state(state_path)
    allowed = {"PASS", "PASS_WITH_WARNING", "BLOCKED", "NOT_APPLICABLE"}
    if args.status not in allowed:
        raise SystemExit(f"Invalid gate status: {args.status}")
    set_gate(state, args.gate, args.status, args.notes)
    state.setdefault("history", []).append({
        "event": "gate_updated",
        "gate": args.gate,
        "status": args.status,
    })
    save_state(state_path, state)
    print(json.dumps({"gate": args.gate, "status": args.status}, indent=2))
    return 0

def cmd_list_commands(args: argparse.Namespace) -> int:
    print(json.dumps(COMMANDS, indent=2, ensure_ascii=False))
    return 0

def cmd_status(args: argparse.Namespace) -> int:
    state = load_state(_state_path(Path(args.workspace), args.id))
    print(json.dumps(state, indent=2, ensure_ascii=False))
    return 0

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="career-os", description="Career OS v5 execution layer")
    p.add_argument("--workspace", default=str(DEFAULT_WORKSPACE))
    sub = p.add_subparsers(dest="command", required=True)

    n = sub.add_parser("new-application")
    n.add_argument("--id", required=True)
    n.add_argument("--job-title", required=True)
    n.add_argument("--employer", required=True)
    n.add_argument("--force", action="store_true")
    n.set_defaults(func=cmd_new_application)

    for command in ["audit-cv", "build-cv", "build-cover-letter", "run-ats", "render-qa"]:
        s = sub.add_parser(command)
        s.add_argument("--id", required=True)
        s.add_argument("--source")
        s.add_argument("--vacancy")
        s.add_argument("--artifact")
        s.add_argument("--notes")
        s.set_defaults(func=lambda args, cmd=command: _run_task_command(args, cmd))

    f = sub.add_parser("final-release")
    f.add_argument("--id", required=True)
    f.set_defaults(func=cmd_final_release)

    sg = sub.add_parser("set-gate")
    sg.add_argument("--id", required=True)
    sg.add_argument("--gate", required=True)
    sg.add_argument("--status", required=True)
    sg.add_argument("--notes")
    sg.set_defaults(func=cmd_set_gate)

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
