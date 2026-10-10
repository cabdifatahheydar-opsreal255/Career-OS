import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from career_os.cli import cmd_render_pdf
from career_os.cover_letter import COVER_LETTER_GATES, review_is_current
from career_os.packets import make_packet
from career_os.planner import next_action


class CoverLetterGateTests(unittest.TestCase):
    def cli(self, workspace, *args):
        return subprocess.run(
            [sys.executable, "-m", "career_os", "--workspace", str(workspace), *args],
            text=True, capture_output=True,
        )

    def prepare(self, workspace, with_letter=True):
        result = self.cli(workspace, "new-application", "--id", "demo",
                          "--job-title", "Analyst", "--employer", "Example Organisation")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.state_path = Path(workspace) / "applications/demo/state.json"
        state = self.read_state()
        state["gates"] = {gate: {"status": "PASS", "notes": "Reviewed"} for gate in (
            "evidence_integrity", "chronology", "eligibility", "ats", "human_voice",
            "regression", "cross_document", "artifact_qa", "success_gate",
        )}
        self.write_state(state)
        if with_letter:
            self.letter = Path(workspace) / "letter.txt"
            self.letter.write_text("Fictional cover-letter artifact for review lifecycle testing.", encoding="utf-8")
            result = self.cli(workspace, "register-artifact", "--id", "demo",
                              "--kind", "cover_letter", "--path", str(self.letter))
            self.assertEqual(result.returncode, 0, result.stderr)

    def read_state(self):
        return json.loads(self.state_path.read_text(encoding="utf-8"))

    def write_state(self, state):
        self.state_path.write_text(json.dumps(state), encoding="utf-8")

    def approve_letter(self, workspace):
        for gate in COVER_LETTER_GATES:
            result = self.cli(workspace, "set-gate", "--id", "demo", "--gate", gate,
                              "--status", "PASS", "--notes", "Fictional specialist review attestation for lifecycle test.")
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_and_undocumented_reviews_block_release(self):
        with tempfile.TemporaryDirectory() as td:
            self.prepare(td)
            result = self.cli(td, "final-release", "--id", "demo")
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)["missing"], list(COVER_LETTER_GATES))
            state = self.read_state()
            for gate in COVER_LETTER_GATES:
                state["gates"][gate] = {"status": "PASS", "notes": "Reviewed"}
            self.write_state(state)
            self.assertEqual(self.cli(td, "final-release", "--id", "demo").returncode, 2)

    def test_review_metadata_conforms_to_gate_schema(self):
        schema = json.loads((Path(__file__).resolve().parents[1] / "schema/application-state.schema.json").read_text())
        gate_schema = schema["properties"]["gates"]["additionalProperties"]
        with tempfile.TemporaryDirectory() as td:
            self.prepare(td)
            self.approve_letter(td)
            for name in COVER_LETTER_GATES:
                gate = self.read_state()["gates"][name]
                self.assertFalse(set(gate) - set(gate_schema["properties"]))
                self.assertTrue(set(gate_schema["required"]).issubset(gate))
                self.assertIn(gate["status"], gate_schema["properties"]["status"]["enum"])
                self.assertIsInstance(gate["notes"], str)
                self.assertIsNotNone(re.fullmatch(gate_schema["properties"]["artifact_sha256"]["pattern"], gate["artifact_sha256"]))

    def test_current_reviews_allow_release_but_in_place_edit_blocks_it(self):
        with tempfile.TemporaryDirectory() as td:
            self.prepare(td)
            self.approve_letter(td)
            self.assertEqual(self.cli(td, "final-release", "--id", "demo").returncode, 0)
            state = self.read_state()
            artifact = Path(state["artifacts"]["cover_letter"])
            artifact.write_text("Rewritten letter requiring fresh reviews.", encoding="utf-8")
            self.assertFalse(review_is_current(self.read_state(), "cover_letter_hook"))
            result = self.cli(td, "final-release", "--id", "demo")
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)["missing"], list(COVER_LETTER_GATES))

    def test_registration_invalidates_approved_reviews_and_release(self):
        with tempfile.TemporaryDirectory() as td:
            self.prepare(td)
            self.approve_letter(td)
            self.cli(td, "final-release", "--id", "demo")
            self.cli(td, "register-artifact", "--id", "demo", "--kind", "cover_letter", "--path", str(self.letter))
            state = self.read_state()
            self.assertEqual(state["release_status"], "NOT_READY")
            for gate in COVER_LETTER_GATES:
                self.assertEqual(state["gates"][gate]["status"], "NOT_RUN")

    def test_pass_requires_notes_and_existing_artifact(self):
        with tempfile.TemporaryDirectory() as td:
            self.prepare(td, with_letter=False)
            result = self.cli(td, "set-gate", "--id", "demo", "--gate", "cover_letter_hook",
                              "--status", "PASS", "--notes", "Reviewed")
            self.assertNotEqual(result.returncode, 0)
            self.prepare_letter_only(td)
            result = self.cli(td, "set-gate", "--id", "demo", "--gate", "cover_letter_hook", "--status", "PASS", "--notes", "  ")
            self.assertNotEqual(result.returncode, 0)

    def prepare_letter_only(self, td):
        letter = Path(td) / "letter.txt"
        letter.write_text("Fictional artifact.", encoding="utf-8")
        self.cli(td, "register-artifact", "--id", "demo", "--kind", "cover_letter", "--path", str(letter))

    def test_no_letter_does_not_require_additional_gates(self):
        with tempfile.TemporaryDirectory() as td:
            self.prepare(td, with_letter=False)
            self.assertEqual(self.cli(td, "final-release", "--id", "demo").returncode, 0)

    def test_export_invalidates_reviews_even_when_bytes_are_unchanged(self):
        from argparse import Namespace
        with tempfile.TemporaryDirectory() as td:
            self.prepare(td)
            self.approve_letter(td)
            artifact = Path(self.read_state()["artifacts"]["cover_letter"])
            with patch("career_os.cli.render_pdf", return_value=artifact), patch("builtins.print"):
                result = cmd_render_pdf(Namespace(workspace=td, id="demo", artifact=str(artifact), kind="cover_letter"))
            self.assertEqual(result, 0)
            self.assertFalse(review_is_current(self.read_state(), "cover_letter_layout"))
            self.assertEqual(self.read_state()["release_status"], "NOT_READY")

    def test_planner_routes_stale_letter_to_review_and_packet_is_not_pass(self):
        with tempfile.TemporaryDirectory() as td:
            self.prepare(td)
            root = Path(td) / "applications/demo"
            for relative in ("inputs/evidence.json", "inputs/vacancy.json", "inputs/positioning.json", "reports/fit.json"):
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("{}", encoding="utf-8")
            state = self.read_state()
            state["artifacts"]["cv"] = "fictional-cv.txt"
            self.assertEqual(next_action(Path(td), "demo", state)["command"], "review-cover-letter")
            self.write_state(state)
            result = self.cli(td, "review-cover-letter", "--id", "demo")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(review_is_current(self.read_state(), "cover_letter_hook"))
            packet = make_packet("build-cover-letter", state, {})
            self.assertIn("cover_letter_checks", packet)
            self.assertIn("Read skills/quality-gates/COVER_LETTER_OPENING_HOOK_STANDARD.md", packet["rules"])


if __name__ == "__main__":
    unittest.main()
