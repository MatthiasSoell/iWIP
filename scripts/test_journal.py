"""Regression tests for the Skill's journal transaction, using synthetic H03 states."""

from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


SKILL_SCRIPTS = Path(__file__).resolve().parents[1] / ".agents/skills/iwip-planungsagent/scripts"
sys.path.insert(0, str(SKILL_SCRIPTS))
import write_journal as journal


COMMON = """## Current State

```yaml
planning_focus: Feedback in einer betrieblichen Ausbildungssituation
main_line: Gemeinsame Fallanalyse mit Perspektivvergleich und Wirkungsanalyse
commitments:
  - {product}
constraints:
  - 90 Minuten
  - Keine externe Recherche
open_item: null
```

## Decision History

```yaml
- id: J-001
  date: 2026-11-25
  type: decision
  content: Drei Feedbackfälle vergleichen.
- id: J-002
  date: 2026-11-25
  type: decision
  content: Vergleichsmatrix zur Ergebnissicherung.
- id: J-003
  date: 2026-11-25
  type: revision
  dialogue_ref: H03.A6
  refers_to: [J-001, J-002]
  content: Einen gemeinsamen Fall analysieren und einen Gesprächsentwurf kommentieren.
"""
A6 = (COMMON.format(product="Gemeinsam kommentierter Gesprächsentwurf") + "```\n").encode()
B3 = (
    COMMON.format(product="Zwei Feedbackstrategien in einer Entscheidungstabelle abwägen")
    + """- id: J-004
  date: 2026-11-25
  type: revision
  dialogue_ref: H03.B3
  refers_to: [J-003]
  content: Bedingte Wahl zwischen zwei Feedbackstrategien in einer Entscheidungstabelle begründen.
```
"""
).encode()


class JournalTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.case = Path(folder.name)
        self.live = self.case / journal.JOURNAL
        self.history = self.case / "journal_history"

    def cli(self, command, *args, candidate=None):
        return subprocess.run(
            [sys.executable, str(SKILL_SCRIPTS / "write_journal.py"), command, str(self.case), *args],
            input=candidate,
            capture_output=True,
        )

    def read(self):
        result = self.cli("read")
        self.assertEqual(result.returncode, 0, result.stderr)
        digest, data = result.stdout.split(b"\n", 1)
        return digest.decode(), data

    def write(self, expected, candidate, *modes):
        return self.cli("write", "--expected", expected, *modes, candidate=candidate)

    def update(self, expected, state, events, *flags):
        data = json.dumps({"state": state, "append": events}).encode()
        return self.cli("update", "--expected", expected, *flags, candidate=data)

    def test_partial_revision_and_retry(self):
        state, history = journal.parse(B3)
        change = history.pop()
        del change["id"]
        original = A6.replace(b"\n", b"\r\n")
        self.live.write_bytes(original)
        digest = self.read()[0]
        summary = self.cli("read", "--summary").stdout
        self.assertEqual(summary.splitlines()[0].decode(), digest)
        self.assertNotIn(b"J-001", summary)
        self.assertEqual(json.loads(summary.split(b"\n", 1)[1])["count"], 3)
        result = self.update(digest, state, [change], "--archive")
        self.assertEqual(result.returncode, 0, result.stderr)
        updated = self.live.read_bytes()
        self.assertIn(original[original.index(b"- id:"):original.rindex(b"```")], updated)
        self.assertEqual(journal.parse(updated), journal.parse(B3))
        self.assertEqual(self.update(digest, state, [change], "--archive").returncode, 1)
        self.assertEqual(self.update(self.read()[0], state, [], "--archive").stdout, b"unchanged\n")
        self.assertEqual(self.live.read_bytes(), updated)
        self.assertEqual([p.read_bytes() for p in self.history.iterdir()], [original])

    def test_standalone_creation_open_resolution_and_reactivation(self):
        state = dict.fromkeys(journal.STATE)
        state.update(commitments=[], constraints=[])
        event = {"date": "2026-12-18", "type": "open", "content": "Dauer?"}
        with patch.dict(os.environ, PATH=""):
            self.assertEqual(self.update("missing", state, []).stdout, b"written\n")
            self.assertEqual(journal.parse(self.live.read_bytes()), (state, []))
            state["open_item"] = "Dauer?"
            self.assertEqual(self.update(self.read()[0], state, [event], "--continue").returncode, 0)
            state.update(open_item=None, constraints=["90 Minuten"])
            answer = dict(event, type="resolved", refers_to="J-001", content="90 Minuten")
            self.assertEqual(self.update(self.read()[0], state, [answer], "--continue").returncode, 0)
            before = self.live.read_bytes()
            state["constraints"] = []
            self.assertEqual(self.update(self.read()[0], state, [], "--archive").returncode, 0)
            after, events = journal.parse(self.live.read_bytes())
            self.assertEqual(after, state)
            self.assertEqual(events, journal.parse(before)[1])
            self.assertEqual([e["id"] for e in events], ["J-001", "J-002"])
            self.assertEqual((self.history / "session_001.md").read_bytes(), before)

    def test_resolution_history(self):
        state = journal.parse(A6)[0]
        opened = dict(type="open", content="Frage", date="2026-12-18")
        done = dict(opened, type="resolved", refers_to="J-001")
        revision = dict(opened, type="revision", refers_to=["J-001", "J-002"])
        events = [opened, opened, revision, done]

        def document(items):
            history = [dict(item, id=f"J-{i:03d}") for i, item in enumerate(items, 1)]
            return f"## Current State\n\n{json.dumps(state)}\n\n## Decision History\n\n{json.dumps(history)}\n".encode()

        self.assertEqual(self.write("missing", document(events)).returncode, 0)
        for original in (events, events + [done]):
            self.live.write_bytes(document(original))
            digest, before = self.read()
            for refs in ("J-001", ["J-001", "J-002"], "J-003", "J-099"):
                bad = [dict(done, refers_to=refs)]
                with self.subTest(refs=refs, count=len(original)):
                    self.assertEqual(self.write(digest, document(original + bad), "--archive").returncode, 1)
                    self.assertEqual(self.update(digest, state, bad, "--archive").returncode, 1)
                    self.assertEqual(self.live.read_bytes(), before)
                    self.assertFalse(self.history.exists())
            more = [revision, opened, dict(done, refers_to=["J-002", "J-003", f"J-{len(original)+2:03d}"])]
            self.assertEqual(self.write(digest, document(original + more), "--continue").returncode, 0)
            self.assertEqual(self.update(self.read()[0], state, [dict(done, refers_to="J-002")],
                                         "--continue").returncode, 1)
            self.live.write_bytes(before)
            self.assertEqual(self.update(digest, state, more, "--continue").returncode, 0)
        with self.assertRaises(ValueError):
            journal.validate(*journal.parse_existing(document(events + [done])))

    def test_heading_layout_and_unfenced_yaml(self):
        old = (b"# Journal\n" + A6.split(b"```yaml")[0] + A6.split(b"```yaml")[1].split(b"```")[0]
               + b"# Decision History\n### J-001\ndate: 2026-12-18\ntype: decision\ncontent: Test\n")
        self.live.write_bytes(old)
        state, events = journal.parse(old)
        change = dict(type="revision", date="2026-12-18", content="Neu", refers_to=["J-001"])
        result = self.update(self.read()[0], state, [change], "--continue")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(journal.parse(self.live.read_bytes())[1], events + [dict(change, id="J-002")])

    def test_invalid_full_writes_leave_case_unchanged(self):
        self.live.write_bytes(A6)
        digest = self.read()[0]
        for old, new in [
            (b"Current State", b"Missing"), (b"Decision History", b"Current State"),
            (b"open_item: null", b""), (b"open_item: null", b"open_item: []"),
            (b"open_item: null", b"open_item: null\nopen_item: null"),
            (b"open_item: null", b"open_item: null\nextra: ok"),
            (b"  - 90 Minuten", b"  - true"), (b"J-004", b"J-003"), (b"J-004", b"J-005"),
            (b"type: decision", b"type: other"), (b"date:", b"created:"),
            (b"2026-11-25", b"2026-02-29"), (b"content:", b"comment:"),
            (b"dialogue_ref: H03.B3", b"dialogue_ref: ' '"), (b"H03.A6", b"H03.X"),
            (b"[J-003]", b"[J-004]"), (b"[J-003]", b"J-999"), (b"[J-003]", b"null"),
            (b"type: revision", b"type: resolved"), (b"J-001, J-002", b"J-002"),
            (b"  dialogue_ref:", b"  rationale: false\n  dialogue_ref:"),
            (b"  dialogue_ref:", b"  extra: ok\n  dialogue_ref:"),
            (b"  dialogue_ref:", b"  date: 2026-11-25\n  dialogue_ref:"),
        ]:
            with self.subTest(old=old, new=new):
                result = self.write(digest, B3.replace(old, new), "--archive")
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertEqual(self.live.read_bytes(), A6)
                self.assertEqual(list(self.case.iterdir()), [self.live])
        for data in [b"", b"\xff", b"invalid", A6.split(b"- id: J-003")[0] + b"```\n"]:
            self.assertEqual(self.write(digest, data, "--archive").returncode, 1)
            self.assertEqual(self.live.read_bytes(), A6)
            self.assertFalse(self.history.exists())

    def test_invalid_base_and_invalid_additions(self):
        state, events = journal.parse(A6)
        invalid = A6.split(b"## Decision History")[1]
        self.assertEqual(self.write("missing", invalid).returncode, 1)
        self.assertFalse(self.live.exists())
        self.live.write_bytes(invalid)
        digest, raw = self.read()
        self.assertEqual(raw, invalid)
        self.assertEqual(self.cli("read", "--summary").returncode, 1)
        self.assertEqual(self.write(digest, B3, "--archive").returncode, 1)
        self.assertEqual(self.update(digest, state, [], "--archive").returncode, 1)
        self.assertEqual(self.live.read_bytes(), invalid)
        self.live.write_bytes(A6)
        for additions in [events, [{}], [dict(type="resolved", content="X", date="2026-12-18")],
                          [dict(type="revision", refers_to=["J-004"], date="2026-12-18", content="X")]]:
            self.assertEqual(self.update(self.read()[0], state, additions, "--archive").returncode, 1)
            self.assertEqual(self.live.read_bytes(), A6)
        self.assertEqual(list(self.case.iterdir()), [self.live])

    def test_parallel_updates(self):
        self.live.write_bytes(A6)
        digest = self.read()[0]
        state, history = journal.parse(A6)

        def attempt(content):
            event = dict(type="decision", date="2026-12-18", content=content)
            return self.update(digest, state, [event], "--archive").returncode

        with ThreadPoolExecutor(max_workers=2) as pool:
            self.assertEqual(sorted(pool.map(attempt, ["A", "B"])), [0, 1])
        events = journal.parse(self.live.read_bytes())[1]
        self.assertEqual(events[:-1], history)
        self.assertEqual(events[-1]["id"], "J-004")
        self.assertEqual([p.read_bytes() for p in self.history.iterdir()], [A6])

    def test_frozen_export_independent_of_journal(self):
        target = self.case / journal.EXPORT
        visible = "# Fall\r\nAufgabe: Vergleicht M1 und M2.\r\n[M1](m1.md)".encode()
        self.assertEqual(self.cli("export-hash").stdout, b"missing\n")
        self.assertEqual(self.cli("export", "--expected", "missing", candidate=visible).returncode, 0)
        self.assertEqual(list(self.case.iterdir()), [target])
        self.assertEqual(target.read_bytes(), visible)
        digest = self.cli("export-hash").stdout.strip().decode()
        self.assertEqual(digest, journal.fingerprint(visible))
        self.assertEqual(self.write("missing", A6).returncode, 0)
        self.assertEqual(self.write(self.read()[0], B3, "--archive").returncode, 0)
        self.assertEqual(target.read_bytes(), visible)
        revised = visible + b"\nEntscheidungstabelle"
        self.assertEqual(self.cli("export", "--expected", "missing", candidate=revised).returncode, 1)
        self.assertEqual(target.read_bytes(), visible)
        self.assertEqual(self.cli("export", "--expected", digest, candidate=revised).returncode, 0)
        self.assertEqual(target.read_bytes(), revised)
        self.assertEqual(self.live.read_bytes(), B3)
        self.assertEqual([p.read_bytes() for p in self.history.iterdir()], [A6])

    def test_existing_journal_rejects_missing_or_conflicting_modes(self):
        self.live.write_bytes(A6)
        expected = self.read()[0]
        for modes in ((), ("--archive", "--continue")):
            with self.subTest(modes=modes):
                result = self.write(expected, B3, *modes)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(b"--archive", result.stderr)
                self.assertIn(b"--continue", result.stderr)
                self.assertFalse(result.stdout)
                self.assertEqual(self.live.read_bytes(), A6)
                self.assertFalse(self.history.exists())

    def test_h03_restart_and_revision(self):
        self.assertEqual(self.read(), ("missing", b""))
        result = self.write("missing", A6)
        self.assertEqual(result.returncode, 0, result.stderr)
        # B1 reads the state. B2 is a wording change with no journal-worthy event.
        a6_digest, loaded = self.read()
        self.assertEqual(loaded, A6)
        self.assertFalse(self.history.exists())
        # An accidental no-op write or explicit reconciliation also stays read-only.
        self.assertEqual(self.write(a6_digest, A6, "--archive").stdout, b"unchanged\n")
        self.assertFalse(self.history.exists())
        self.assertEqual(self.read(), (a6_digest, A6))

        result = self.write(a6_digest, B3, "--archive")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.live.read_bytes(), B3)
        self.assertEqual((self.history / "session_001.md").read_bytes(), A6)
        self.assertFalse((self.case / "planning_state.md").exists())
        # Retrying the identical transaction doesn't create a second snapshot or event.
        self.assertEqual(self.write(a6_digest, B3, "--archive").stdout, b"unchanged\n")
        # A further change in the same session uses --continue.
        later = B3.replace(b"90 Minuten", b"120 Minuten")
        self.assertEqual(self.write(self.read()[0], later, "--continue").returncode, 0)
        self.assertEqual(self.live.read_bytes(), later)
        self.assertEqual(list(self.history.iterdir()), [self.history / "session_001.md"])
        self.assertEqual((self.history / "session_001.md").read_bytes(), A6)

    def test_appends_after_existing_snapshot_without_overwriting(self):
        # CRLF and non-ASCII must survive byte-for-byte in the snapshot.
        original = A6.replace(b"\n", b"\r\n")
        self.live.write_bytes(original)
        self.history.mkdir()
        first = self.history / "session_009.md"
        first.write_bytes(b"older")
        result = self.write(self.read()[0], B3, "--archive")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(first.read_bytes(), b"older")
        self.assertEqual((self.history / "session_010.md").read_bytes(), original)

    def test_failed_staging_leaves_current_journal_untouched(self):
        self.live.write_bytes(A6)
        with patch.object(journal.os, "fsync", side_effect=OSError("stage interrupted")):
            with self.assertRaisesRegex(OSError, "stage interrupted"):
                journal.write_journal(self.case, journal.fingerprint(A6), B3, "archive")
        self.assertEqual(list(self.case.iterdir()), [self.live])
        self.assertEqual(self.live.read_bytes(), A6)

    def test_failed_snapshot_leaves_current_journal_untouched(self):
        self.live.write_bytes(A6)
        with patch.object(journal.os, "link", side_effect=OSError("archive interrupted")):
            with self.assertRaisesRegex(OSError, "archive interrupted"):
                journal.write_journal(self.case, journal.fingerprint(A6), B3, "archive")
        self.assertEqual(list(self.history.iterdir()), [])
        self.assertEqual(self.live.read_bytes(), A6)

    def test_failed_replace_reuses_existing_snapshot_on_retry(self):
        self.live.write_bytes(A6)
        expected = journal.fingerprint(A6)
        with patch.object(journal.os, "replace", side_effect=OSError("replace interrupted")):
            with self.assertRaisesRegex(OSError, "replace interrupted"):
                journal.write_journal(self.case, expected, B3, "archive")
        self.assertEqual(self.live.read_bytes(), A6)
        snapshot = self.history / "session_001.md"
        self.assertEqual(snapshot.read_bytes(), A6)
        before = snapshot.stat()

        result = self.write(expected, B3, "--archive")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.live.read_bytes(), B3)
        self.assertEqual(snapshot.stat().st_ino, before.st_ino)
        self.assertEqual(snapshot.stat().st_mtime_ns, before.st_mtime_ns)
        self.assertEqual(list(self.history.iterdir()), [snapshot])

    def test_retry_after_replace_but_before_confirmation(self):
        self.live.write_bytes(A6)
        expected = journal.fingerprint(A6)
        fsync = os.fsync

        def fail_after_replace(fd):
            if self.live.read_bytes() == B3:
                raise OSError("confirmation interrupted")
            fsync(fd)

        with patch.object(journal.os, "fsync", side_effect=fail_after_replace):
            with self.assertRaisesRegex(OSError, "confirmation interrupted"):
                journal.write_journal(self.case, expected, B3, "archive")
        self.assertEqual(self.live.read_bytes(), B3)
        self.assertEqual((self.history / "session_001.md").read_bytes(), A6)
        result = self.write(expected, B3, "--archive")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, b"unchanged\n")
        self.assertEqual(len(list(self.history.iterdir())), 1)

    def test_stale_base_is_rejected_before_archiving(self):
        self.live.write_bytes(A6)
        digest, _ = self.read()
        intervening = A6.replace(b"90 Minuten", b"120 Minuten")
        self.live.write_bytes(intervening)
        result = self.write(digest, B3, "--archive")
        self.assertEqual(result.returncode, 1)
        self.assertFalse(result.stdout)
        self.assertEqual(self.live.read_bytes(), intervening)
        self.assertFalse(self.history.exists())

    def test_parallel_writers_get_one_commit_and_one_conflict(self):
        self.live.write_bytes(A6)
        expected = self.read()[0]
        candidates = [B3, B3.replace(b"90 Minuten", b"120 Minuten")]
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda candidate: self.write(expected, candidate, "--archive"), candidates))
        self.assertEqual(sorted(result.returncode for result in results), [0, 1])
        winner = next(data for data, result in zip(candidates, results) if result.returncode == 0)
        self.assertEqual(self.live.read_bytes(), winner)
        self.assertEqual((self.history / "session_001.md").read_bytes(), A6)
        self.assertEqual(len(list(self.history.iterdir())), 1)

    def test_symlink_targets_are_rejected(self):
        with tempfile.TemporaryDirectory() as outside:
            elsewhere = Path(outside) / journal.JOURNAL
            elsewhere.write_bytes(A6)
            self.live.symlink_to(elsewhere)
            self.assertEqual(self.cli("read").returncode, 1)
            self.assertEqual(self.write(journal.fingerprint(A6), B3, "--archive").returncode, 1)
            self.assertEqual(elsewhere.read_bytes(), A6)
            self.live.unlink()
            self.live.write_bytes(A6)
            self.history.symlink_to(outside)
            result = self.write(self.read()[0], B3, "--archive")
            self.assertEqual(result.returncode, 1)
            self.assertFalse(result.stdout)
            self.assertEqual(self.live.read_bytes(), A6)
            self.assertEqual(os.listdir(outside), [journal.JOURNAL])


if __name__ == "__main__":
    unittest.main()
