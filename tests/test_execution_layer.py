import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class ExecutionLayerTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "-m", "career_os", *args],
            text=True,
            capture_output=True,
            check=False,
        )

    def test_new_application_and_status(self):
        with tempfile.TemporaryDirectory() as td:
            result = self.run_cli(
                "--workspace", td,
                "new-application",
                "--id", "demo",
                "--job-title", "Analyst",
                "--employer", "Example Org",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            state = Path(td) / "applications" / "demo" / "state.json"
            self.assertTrue(state.exists())
            data = json.loads(state.read_text(encoding="utf-8"))
            self.assertEqual(data["current_stage"], "INTAKE")

    def test_build_cv_packet(self):
        with tempfile.TemporaryDirectory() as td:
            self.run_cli(
                "--workspace", td,
                "new-application",
                "--id", "demo",
                "--job-title", "Analyst",
                "--employer", "Example Org",
            )
            result = self.run_cli(
                "--workspace", td,
                "build-cv",
                "--id", "demo",
                "--source", "evidence.json",
                "--vacancy", "vacancy.json",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            packet = Path(td) / "applications" / "demo" / "packets" / "build-cv.json"
            self.assertTrue(packet.exists())

    def test_set_gate(self):
        with tempfile.TemporaryDirectory() as td:
            self.run_cli(
                "--workspace", td,
                "new-application",
                "--id", "demo",
                "--job-title", "Analyst",
                "--employer", "Example Org",
            )
            result = self.run_cli(
                "--workspace", td,
                "set-gate",
                "--id", "demo",
                "--gate", "evidence_integrity",
                "--status", "PASS",
                "--notes", "Fixture evidence passed.",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            state = Path(td) / "applications" / "demo" / "state.json"
            data = json.loads(state.read_text(encoding="utf-8"))
            self.assertEqual(data["gates"]["evidence_integrity"]["status"], "PASS")

    def test_final_release_blocks_without_gates(self):
        with tempfile.TemporaryDirectory() as td:
            self.run_cli(
                "--workspace", td,
                "new-application",
                "--id", "demo",
                "--job-title", "Analyst",
                "--employer", "Example Org",
            )
            result = self.run_cli("--workspace", td, "final-release", "--id", "demo")
            self.assertEqual(result.returncode, 2)
            self.assertIn("BLOCKED", result.stdout)

if __name__ == "__main__":
    unittest.main()
