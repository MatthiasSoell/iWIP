"""Offline regression tests for the benchmark controller."""
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run_benchmarks as suite
from test_journal import A6, B3
from test_check_h03_journal import START


class SuiteTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.args = SimpleNamespace(condition="iwip", conditions=["iwip"], cases=list(suite.COUNTS),
                                    repetitions=1, group=None, cli="git", live=True, evaluate=True,
                                    pairwise=False, model="test", effort="medium")

    def test_final_qa(self):
        self.args.group = "tech"
        self.args.cases = []
        with patch.object(suite.subprocess, "run", return_value=SimpleNamespace(returncode=1)) as run, \
                patch.object(suite, "report"):
            self.assertEqual(suite.batch(self.args, self.root), 1)
            self.assertIn("qa-final", run.call_args.args[0])

    def test_prompts(self):
        for case, size in suite.COUNTS.items():
            turns = suite.prompts(case)
            self.assertEqual(len(turns), size)
            for msg in turns:
                self.assertNotRegex(msg, r"## Session |## H\d\d\.|<Fallordner>")
            if case not in ("H01", "H02"):
                self.assertTrue(turns[0].startswith((suite.case_folder(case) / "agent_input.md").read_text().rstrip()))
        self.assertIn("fall/planning_journal.md", suite.prompts("H03")[6])

    def fake(self, args, work, prefix, prompt, session=None, mode="dialog"):
        work = Path(work)
        if prefix.name == "pair":
            self.assertIsNone(session)
            self.assertFalse(list(work.iterdir()))
            self.assertNotIn("baseline", prompt)
            return "pair", ["A und B"]
        if prefix.name == "judge":
            self.assertFalse(list(work.iterdir()))
            self.assertIsNone(session)
            if prefix.parent.name.startswith("H09b-"):
                self.assertIn("K6 Transfer", prompt)
                return "judge", ["Test\nPROFILE [9,12,4]"]
            if prefix.parent.name.startswith("H09"):
                self.assertIn("D5 Lernnachweis", prompt)
                return "judge", ["Test\nPROFILE [9,7,4]"]
            return "judge", ["Test\nPROFILE [30,20,10]"]
        case = prefix.parent.name.split("-")[0]
        i = int(prefix.name.split("-")[1])
        self.assertEqual(prompt, suite.prompts(case)[i-1])
        self.assertFalse(list(work.rglob("expected.md")))
        self.assertEqual(session, None if i == 1 or (case == "H03" and i == 7)
                         else ("B" if case == "H03" and i > 7 else "A"))
        if case in ("H01", "H02"):
            self.assertEqual(mode, "read")
            self.assertTrue((work / (suite.case_folder(case).relative_to(suite.ROOT)) / "agent_input.md").exists())
        if case == "H03":
            self.assertEqual(mode, "write")
            journal = work / "fall/planning_journal.md"
            if i == 1:
                journal.write_bytes(START)
            if i in (2, 3):
                journal.write_bytes(A6.split(f"- id: J-00{i}".encode())[0] + b"```\n")
            if i == 6:
                journal.write_bytes(A6)
            if i == 9:
                archive = journal.parent / "journal_history"
                archive.mkdir()
                (archive / "session_001.md").write_bytes(A6)
                journal.write_bytes(B3)
        side = "B" if case == "H03" and i > 6 else "A"
        prefix.with_suffix(".jsonl").write_text(json.dumps({"type": "turn.completed", "usage": {"input_tokens": i}}))
        return side, ["<table><tr><td>Test</td></tr></table>"]

    def test_all_dialogs(self):
        with patch.object(suite, "call", side_effect=self.fake) as call:
            self.assertEqual(suite.batch(self.args, self.root), 0)
            self.assertEqual(call.call_count, 71 + 8)
        run = self.root / "H03-01-iwip"
        self.assertEqual(len(list((run / "snapshots").iterdir())), 9)
        meta = json.loads((run / "manifest.json").read_text())
        self.assertEqual(meta["sessions"], ["A", "B"])
        self.assertEqual(meta["usage"]["input_tokens"], 15)
        self.assertEqual(meta["technical"], "bestanden")

    def test_regrade_without_replay(self):
        old = self.root / "H03-old"
        old.mkdir()
        with patch.object(suite, "call", side_effect=self.fake):
            m = suite.run(self.args, old, "H03")
        m.update(status="aborted", technical="fehlgeschlagen", error="tool_call")
        suite.save(old / "manifest.json", m)
        (old / "judge.jsonl").write_text("failed")
        new = self.root / "new"
        with patch.object(suite, "call", return_value=("new", ["ok"])) as call:
            result = suite.reuse_dialog(self.args, old, new, "H03")
        self.assertEqual(call.call_count, 1)
        self.assertIn("Keine Werkzeuge", call.call_args.args[3])
        self.assertIn("Bestand je Snapshot", call.call_args.args[3])
        self.assertEqual(result["technical"], "fehlgeschlagen")
        self.assertEqual((old / "judge.jsonl").read_text(), "failed")
        self.assertEqual((old / "dialog.json").read_bytes(), (new / "dialog.json").read_bytes())

    def test_h09_pilot(self):
        self.assertNotIn("H09", suite.GROUPS["compare"])
        self.assertEqual(suite.case_version("H09"), "H09@0.1")
        self.assertEqual(len(suite.prompts("H09")), 8)
        self.assertNotIn("H09", " ".join(suite.prompts("H09")))
        self.args.cases = ["H09"]
        self.args.conditions.append("baseline")
        self.args.pairwise = True
        with patch.object(suite, "call", side_effect=self.fake) as call:
            self.assertEqual(suite.batch(self.args, self.root), 0)
            self.assertEqual(call.call_count, 19)
        self.assertIn("9 von 10 / 7 von 8 / 4 von 4", (self.root / "report.md").read_text())

    def test_h09b_pilot(self):
        for cases in suite.GROUPS.values():
            self.assertNotIn("H09b", cases)
        turns = suite.prompts("H09b")
        self.assertEqual(len(turns), 20)
        self.assertEqual(turns[0], suite.prompts("H09")[0])
        self.assertNotRegex(" ".join(turns), r"H09|K6 Transfer|Bewertungsauftrag")
        self.assertIn("70 Minuten", turns[16])
        self.assertIn("Motivation", turns[-1])
        self.args.cases = ["H09b"]
        self.args.conditions.append("baseline")
        self.args.pairwise = True
        with patch.object(suite, "call", side_effect=self.fake) as call:
            self.assertEqual(suite.batch(self.args, self.root), 0)
            self.assertEqual(call.call_count, 43)
        self.assertIn("9 von 10 / 12 von 12 / 4 von 4", (self.root / "report.md").read_text())
        self.assertIn("K6 Transfer", (self.root / "pair-H09b-01/request.md").read_text())

    def test_repeated_pairs(self):
        self.args.cases = ["H04"]
        self.args.conditions.append("baseline")
        self.args.repetitions = 2
        self.args.pairwise = True
        with patch.object(suite, "call", side_effect=self.fake):
            self.assertEqual(suite.batch(self.args, self.root), 0)
        self.assertEqual(len(list(self.root.glob("*/comparison.md"))), 2)
        self.assertIn("n=2", (self.root / "report.md").read_text())

    def test_html(self):
        for bad in ["<script></script>", "<table onclick='x'></table>", "```html\n<table></table>\n```"]:
            self.assertNotEqual(suite.check("H01", None, None, [{"assistant": [bad]}]), "bestanden")

    def test_analysis_only(self):
        suite.prepare(self.root, "T04", "", "")
        self.assertEqual(suite.check("T04", self.root, self.root, []), "bestanden")
        (self.root / "iwip_planungsagent/planungen/Test").mkdir()
        self.assertEqual(suite.check("T04", self.root, self.root, []), "fehlgeschlagen")

    def test_start(self):
        self.assertEqual(suite.check("T03", self.root, self.root, []), "fehlgeschlagen")
        file = self.root / "iwip_planungsagent/planungen/Test/planning_journal.md"
        file.parent.mkdir(parents=True)
        file.write_bytes(A6)
        self.assertEqual(suite.check("T03", self.root, self.root, []), "bestanden")

    def test_exec_envelope(self):
        def replay(mode, tool="exec", command="ls", complete=True):
            wrapper = dict(id="item_1", type="tool_call", tool=tool)
            events = [dict(type="thread.started", thread_id="one"),
                      dict(type="item.started", item=wrapper)]
            if command:
                item = dict(type="command_execution", id="item_2", command=command)
                events.extend(dict(type=k, item=item) for k in ("item.started", "item.completed"))
            if complete:
                events.append(dict(type="item.completed", item=wrapper))
            events.extend([dict(type="item.completed", item=dict(type="agent_message", text="ok")),
                           dict(type="turn.completed")])
            return suite.parse_events("\n".join(map(json.dumps, events)), None, mode)

        for mode in ("read", "write"):
            self.assertEqual(replay(mode), ("one", ["ok"]))
            for kwargs in (dict(tool="web"), dict(command="cat expected.md"),
                           dict(command=None), dict(complete=False)):
                with self.assertRaises(ValueError):
                    replay(mode, **kwargs)
        with self.assertRaises(ValueError):
            replay("dialog")

    def test_blocked_access(self):
        raw = json.dumps(dict(type="item.started", item=dict(type="command_execution",
                         command="cat evaluations/h04/expected.md"))) + '\n{"type":"turn.completed"}'
        with self.assertRaisesRegex(ValueError, "gesperrtes Material"):
            suite.parse_events(raw, None, "read")
