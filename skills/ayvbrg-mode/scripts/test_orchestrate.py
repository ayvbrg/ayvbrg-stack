from __future__ import annotations

import json
import pathlib
import subprocess
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("orchestrate.py")


class OrchestrateTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.store = pathlib.Path(self.temporary.name) / "store"
        self.invoke("init")

    def tearDown(self):
        self.temporary.cleanup()

    def invoke(self, *args: str, check: bool = True):
        result = subprocess.run(
            [
                "uv",
                "run",
                "--no-project",
                str(SCRIPT),
                "--store",
                str(self.store),
                "--json",
                *args,
            ],
            text=True,
            capture_output=True,
            check=False,
        )
        if check and result.returncode != 0:
            self.fail(result.stderr or result.stdout)
        return result

    def value(self, *args: str):
        return json.loads(self.invoke(*args).stdout)

    def test_units_are_durable(self):
        self.value(
            "unit",
            "add",
            "auth-users",
            "--track",
            "backend",
            "--brief",
            "briefs/auth.md",
        )
        self.value(
            "unit",
            "set",
            "auth-users",
            "--state",
            "working",
            "--branch",
            "auth-users",
            "--pr",
            "42",
            "--sha",
            "abc",
        )
        unit = self.value("unit", "get", "auth-users")
        self.assertEqual(
            (unit["state"], unit["pr"], unit["sha"]), ("working", "42", "abc")
        )

    def test_ledger_is_keyed_by_pr_and_sha(self):
        self.value(
            "ledger",
            "record",
            "42",
            "abc",
            "unit-test-verified",
            "--evidence",
            "reports/42.md",
        )
        self.assertEqual(
            self.value("ledger", "check", "42", "abc")["verdict"], "unit-test-verified"
        )
        missing = self.invoke("ledger", "check", "42", "def", check=False)
        self.assertEqual(missing.returncode, 2)
        self.assertEqual(json.loads(missing.stdout)["verdict"], "NOT-VERIFIED")

    def test_inbox_drain_removes_only_drained_rows(self):
        self.value(
            "inbox",
            "push",
            "worker-1",
            "auth-users",
            "done",
            "--report",
            "reports/auth.md",
        )
        self.assertEqual(self.value("inbox", "count"), 1)
        rows = self.value("inbox", "drain")
        self.assertEqual(rows[0]["unit"], "auth-users")
        self.assertEqual(self.value("inbox", "count"), 0)

    def test_gates_and_standing_orders_survive_status_render(self):
        self.value("standing", "add", "Workers never rebase")
        self.value(
            "gate",
            "park",
            "schema",
            "--question",
            "Which schema?",
            "--options",
            "A,B",
            "--default",
            "A",
        )
        status = self.value("status")
        self.assertEqual(status["summary"]["openGateIds"], ["schema"])
        self.assertTrue((self.store / "status.md").exists())
        self.value("gate", "resolve", "schema", "--answer", "B")
        self.assertEqual(self.value("gate", "list"), [])

    def test_tsv_cells_cannot_inject_spreadsheet_formulas(self):
        self.value("unit", "add", "formula", "--track", "=cmd")
        self.assertIn("'=cmd", (self.store / "units.tsv").read_text())


if __name__ == "__main__":
    unittest.main()
