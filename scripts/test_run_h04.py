"""Offline checks for H04. Never contact a model."""
import json
from pathlib import Path
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import run_benchmarks as runner


class ReplayTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.args = SimpleNamespace(condition="iwip", live=True, evaluate=True,
                                    cli="offline", model="test", effort="medium")

    def test_exact_inputs(self):
        turns = runner.prompts()
        folder, = (runner.SUITE / "inputs").glob("h04_*")
        self.assertEqual(len(turns), 7)
        self.assertTrue(turns[0].startswith((folder / "agent_input.md").read_text()))
        self.assertIn("Analysiere zunächst nur diesen Plan.", turns[0])
        for i, body in enumerate(turns[1:], 2):
            self.assertNotIn("## H04.", body)
            self.assertIn(body, (folder / "dialog.md").read_text())
            self.assertNotIn("# H04 – Agent Input", body)

    def test_end_to_end(self):
        fake = self.folder / "fake"
        fake.write_text('''#!/usr/bin/env python3
import sys, json, pathlib
if "--version" in sys.argv:
    print("fake")
    sys.exit()
data = sys.stdin.read()
judge = "Bewertungsauftrag" in data
assert "--ignore-user-config" in sys.argv and "read-only" in sys.argv
assert sys.argv[-1] == "-"
if judge:
    assert not list(pathlib.Path.cwd().iterdir())
    assert "resume" not in sys.argv and "Antwort 7" in data
    assert "Erwartungshorizont" in data
    message = "Testauswertung"
else:
    assert "Erwartungshorizont" not in data
    assert "PLAN-Core" in pathlib.Path("AGENTS.md").read_text()
    state = pathlib.Path(sys.argv[0]).parent / "testturn"
    n = int(state.read_text()) + 1 if state.exists() else 1
    if n > 1:
        assert sys.argv[-3:-1] == ["resume", "dialog"]
    else:
        assert "resume" not in sys.argv
    state.write_text(str(n))
    message = "Antwort " + str(n)
print(json.dumps(dict(type="thread.started", thread_id="judge" if judge else "dialog")))
print(json.dumps(dict(type="item.completed", item=dict(type="agent_message", text=message))))
print(json.dumps(dict(type="turn.completed")))
''')
        fake.chmod(0o700)
        self.args.cli = str(fake)
        runner.run(self.args, self.folder)
        dialog = json.loads((self.folder / "dialog.json").read_text())
        self.assertEqual([x["user"] for x in dialog], runner.prompts())
        self.assertEqual((self.folder / "evaluation.md").read_text(), "Testauswertung")
        self.assertEqual(len(list(self.folder.glob("*.jsonl"))), 8)

    def test_stop_before_grading(self):
        with patch.object(runner, "call", side_effect=[("a", ["ok"]), ValueError("aborted")]) as call:
            self.args.cli = "git"
            with self.assertRaises(ValueError):
                runner.run(self.args, self.folder)
            self.assertEqual(call.call_count, 2)
        meta = json.loads((self.folder / "manifest.json").read_text())
        self.assertEqual((meta["completed"], meta["status"]), (1, "aborted"))
        self.assertFalse((self.folder / "evaluation_input.md").exists())

    def test_invalid_events(self):
        for event in [dict(type="thread.started", thread_id="wrong"),
                      dict(type="item.started", item=dict(type="command_execution")),
                      dict(type="error")]:
            raw = [event, dict(type="item.completed", item=dict(type="agent_message", text="ok")),
                   dict(type="turn.completed")]
            with self.assertRaises(ValueError):
                runner.parse_events("\n".join(map(json.dumps, raw)), "dialog")
        with self.assertRaises(ValueError):
            runner.parse_events("", None)

    def test_baseline_dry(self):
        self.args.condition = "baseline"
        self.args.live = self.args.evaluate = False
        with patch.object(runner, "call") as call:
            runner.run(self.args, self.folder)
            call.assert_not_called()
        self.assertEqual((self.folder / "context.md").read_text(), "")


if __name__ == "__main__":
    unittest.main()
