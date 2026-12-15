import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "fbx-verify"


class EvidenceTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.required = {"F-01": {"expect": "Draft retained", "via": "browser"}}
        self.row = {"status": "pass", "via": "browser", "evidence": "draft matched"}
        self.report = {"revision": "new", "results": {"F-01": self.row}}

    def check(self, code, message):
        root = Path(self.temp.name)
        for name, data in (("plan", self.required), ("report", self.report)):
            raw = data if isinstance(data, str) else json.dumps(data)
            (root / name).write_text(raw, encoding="utf-8")
        run = subprocess.run(
            [sys.executable, str(SKILL / "scripts/check.py"), "plan", "report",
             "--revision", "new"], cwd=root, capture_output=True, text=True, timeout=10)
        output = run.stdout + run.stderr
        self.assertEqual(run.returncode, code, output)
        self.assertIn(message, output)

    def test_pass(self):
        self.check(0, "1/1")

    def test_missing(self):
        self.report["results"] = {}
        self.check(1, "F-01: missing")

    def test_bad_status(self):
        for status, code in [("unverified", 1), ("fail", 1), ("green", 2)]:
            with self.subTest(status=status):
                self.row["status"] = status
                self.check(code, "F-01")

    def test_stale(self):
        self.report["revision"] = "old"
        self.check(1, "revision differs")

    def test_wrong_boundary(self):
        self.row["via"] = "mock"
        self.check(1, "expected 'browser'")

    def test_no_evidence(self):
        self.row["evidence"] = "  "
        self.check(2, "nonempty text")

    def test_unexpected(self):
        self.report["results"]["X2"] = self.row
        self.check(2, "unexpected result")

    def test_empty_contract(self):
        self.required = {}
        self.check(2, "nonempty JSON")

    def test_duplicate(self):
        self.report = '{"results": {"F1": {}, "F1": {}}}'
        self.check(2, "duplicate key")

    def test_invalid_inputs(self):
        for data in ["{", [], {"F1": {"via": "browser"}}, {"F1": None}]:
            with self.subTest(data=data):
                self.required = data
                self.check(2, "Invalid input")

    def test_documented_example(self):
        examples = re.findall(r"```json\n(.*?)\n```", (SKILL / "references/coverage.md").read_text(encoding="utf-8"), re.S)
        self.required, self.report = map(json.loads, examples)
        self.report["revision"] = "new"
        self.check(1, "B1: fail")
        self.check(1, "X1: missing")


if __name__ == "__main__":
    unittest.main()
