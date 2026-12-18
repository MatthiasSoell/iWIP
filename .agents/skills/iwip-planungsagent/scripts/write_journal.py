"""Read or atomically update a journal or frozen export in an already approved case folder."""

import argparse
from contextlib import contextmanager
from datetime import date
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile


JOURNAL = "planning_journal.md"
EXPORT = "planning_state.md"
SNAPSHOT_NAME = re.compile(r"session_(\d{3,})\.md")

STATE = {"planning_focus", "main_line", "commitments", "constraints", "open_item"}
REQUIRED = {"id", "date", "type", "content"}
OPTIONAL = {"rationale", "rejected_alternative", "dialogue_ref", "refers_to"}
SECTIONS = re.compile(r"^#{1,2} (Current State|Decision History)[ \t]*\r?\n", re.M)
ENTRY = re.compile(r"^#{2,4} (J-[0-9]+)[ \t]*\r?\n", re.M)
FENCE = re.compile(r"\s*```ya?ml[ \t]*\r?\n(.*?)^```[ \t]*\s*", re.M | re.S)


def unique_mapping(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Doppelter Schlüssel.")
    return result


# JSON is a YAML subset. Only older, non-JSON blocks need a YAML reader.
# Use the same safe loader as repository QA, without loading repository files.
YAML_READER = r"""
require 'yaml'
require 'json'
require 'date'
def check(node, key = nil)
  abort 'YAML-Tags oder Aliase' if node.tag || node.alias?
  if node.mapping?
    keys = node.children.each_slice(2).map do |k, v|
      abort 'Ungültiger Schlüssel' unless k.scalar? && !k.tag
      check(v, k.value)
      k.value
    end
    abort 'Doppelter Schlüssel oder Merge' if keys.uniq != keys || keys.include?('<<')
  elsif node.sequence?
    node.children.each { |child| check(child) }
  elsif node.plain && node.value.match?(/\A[0-9]{4}-[0-9]{1,2}-[0-9]{1,2}\z/)
    abort 'Datum als Text bitte zitieren' unless key == 'date' && node.value.size == 10
  end
end
puts JSON.generate(JSON.parse(STDIN.read).map do |source|
  docs = YAML.parse_stream(source).children
  abort 'Genau ein YAML-Dokument erwartet' unless docs.size == 1
  check(docs.first.root)
  YAML.safe_load(source, permitted_classes: [Date])
end)
"""


def blocks(parts):
    sources = []
    for part in parts:
        fence = FENCE.fullmatch(part)
        sources.append(fence[1] if fence else part)
    try:
        return [json.loads(source, object_pairs_hook=unique_mapping) for source in sources]
    except json.JSONDecodeError:
        try:
            result = subprocess.run(["ruby", "-e", YAML_READER], input=json.dumps(sources).encode(),
                                    capture_output=True)
        except FileNotFoundError:
            raise ValueError("Für dieses YAML-Format wird Ruby mit Psych benötigt.") from None
        if result.returncode:
            raise ValueError("Ungültiges oder nicht unterstütztes YAML. Prüfe auch doppelte Schlüssel.")
        return json.loads(result.stdout)


def validate(state, events, *, historical=0):
    def text(value):
        return isinstance(value, str) and value.strip()

    if not isinstance(state, dict) or state.keys() != STATE:
        raise ValueError("Current State braucht genau die fünf Arbeitsfelder.")
    for key, value in state.items():
        if key in ("commitments", "constraints"):
            if not isinstance(value, list) or not all(map(text, value)):
                raise ValueError(f"{key} braucht eine Textliste.")
        elif value is not None and not text(value):
            raise ValueError(f"{key} braucht Text oder null.")

    if not isinstance(events, list):
        raise ValueError("Decision History braucht eine Liste.")
    seen, opened, closed = set(), set(), set()
    for number, event in enumerate(events, 1):
        identifier = f"J-{number:03d}"
        if (not isinstance(event, dict) or not REQUIRED <= event.keys() <= REQUIRED | OPTIONAL
                or event["id"] != identifier or event["type"] not in ("decision", "revision", "open", "resolved")):
            raise ValueError(f"Felder, Typ oder ID für {identifier} ungültig.")
        for key in event.keys() - {"refers_to"}:
            if not text(event[key]):
                raise ValueError(f"{identifier} braucht Text in {key}.")
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", event["date"]):
            raise ValueError(f"{identifier} braucht ein ISO-Datum.")
        date.fromisoformat(event["date"])
        refs = event.get("refers_to", [])
        if isinstance(refs, str):
            refs = [refs]
        if (not isinstance(refs, list) or not all(text(ref) and ref in seen for ref in refs)
                or (event["type"] == "resolved" and not opened.intersection(refs))):
            raise ValueError(f"Ungültiger oder fehlender Bezug für {identifier}.")
        if event["type"] == "resolved":
            # Older journals allowed repeated resolutions. Replay their effects
            # but enforce uniqueness only beyond the unchanged history.
            if number > historical and closed.intersection(refs):
                raise ValueError(f"Bereits erledigter Bezug für {identifier}.")
            closed.update(opened.intersection(refs))
        seen.add(identifier)
        if event["type"] == "open":
            opened.add(identifier)


def parse(data, *, historical=0):
    prefix, *sections = SECTIONS.split(data.decode("utf-8"))
    if sections[::2] != ["Current State", "Decision History"] or any(
            line.strip() and not line.startswith("# ") for line in prefix.lstrip("\ufeff").splitlines()):
        raise ValueError("Current State und Decision History erwartet.")
    _, state_body, _, history = sections
    intro, *entries = ENTRY.split(history)
    if entries:
        if intro.strip():
            raise ValueError("Gemischte Historienformate.")
        state, *events = blocks([state_body, *entries[1::2]])
        for identifier, event in zip(entries[::2], events):
            if not isinstance(event, dict) or event.setdefault("id", identifier) != identifier:
                raise ValueError("Abweichende Ereigniskennung.")
    else:
        state, events = blocks([state_body, history])
    validate(state, events, historical=historical)
    return state, events


def parse_existing(data):
    """Only for bytes already read from the stored journal."""
    return parse(data, historical=sys.maxsize)


def append_history(body, additions, count):
    if not additions:
        return body
    newline = "\r\n" if "\r\n" in body else "\n"
    items = [json.dumps(event, ensure_ascii=False) for event in additions]
    if ENTRY.search(body):
        return body + newline + "".join(
            f"### {event['id']}{newline}{item}{newline}" for event, item in zip(additions, items)
        )
    fence = FENCE.fullmatch(body)
    source = fence[1] if fence else body
    if source.lstrip().startswith("[") and source.rstrip().endswith("]"):
        index = len(source[:source.rindex("]")].rstrip())
        separator = "," if count and not source[:index].rstrip().endswith(",") else ""
        updated = source[:index] + separator + newline + ("," + newline).join(items) + source[index:]
    else:
        indent = re.search(r"^( *)- ", source, re.M)
        if not indent:
            raise ValueError("Für dieses YAML-Layout vollständiges write verwenden.")
        updated = source if source.endswith("\n") else source + newline
        updated += "".join(indent[1] + "- " + item + newline for item in items)
    return body[:fence.start(1)] + updated + body[fence.end(1):] if fence else updated


def update(previous, payload):
    change = json.loads(payload.decode("utf-8"), object_pairs_hook=unique_mapping)
    if (not isinstance(change, dict) or change.keys() != {"state", "append"}
            or not isinstance(change["append"], list)):
        raise ValueError("Erwartet state und append (Liste).")
    state, additions = change["state"], change["append"]
    old_state, events = parse_existing(previous) if previous is not None else (None, [])
    for event in additions:
        if not isinstance(event, dict) or "id" in event:
            raise ValueError("Neue Ereignisse ohne ID angeben.")
        event["id"] = f"J-{len(events) + 1:03d}"
        events.append(event)
    validate(state, events, historical=len(events) - len(additions))
    if state == old_state and not additions:
        return previous

    def section(name, value):
        body = json.dumps(value, ensure_ascii=False, indent=2)
        return f"## {name}\n\n```yaml\n{body}\n```\n"

    if previous is None:
        return (section("Current State", state) + "\n" + section("Decision History", events)).encode()

    original = previous.decode()
    start, end = SECTIONS.finditer(original)
    history = append_history(original[end.end():], additions, len(events) - len(additions))
    result = (original[:start.start()] + section("Current State", state) + "\n" + end[0] + history).encode()
    # Check the actual merge, including indentation, fences and multiline scalars.
    if parse(result, historical=len(events) - len(additions)) != (state, events):
        raise ValueError("Zusammenführung würde Journaldaten ändern.")
    return result


@contextmanager
def open_directory(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        yield fd
    finally:
        os.close(fd)


def read_file(path):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as source:
        if not stat.S_ISREG(os.fstat(source.fileno()).st_mode):
            raise ValueError(f"Keine regulaere Datei: {path}")
        return source.read()


def read_target(folder, filename=JOURNAL):
    try:
        return read_file(folder / filename)
    except FileNotFoundError:
        return None


def fingerprint(data):
    return "missing" if data is None else hashlib.sha256(data).hexdigest()


@contextmanager
def staged_file(folder, data):
    fd, name = tempfile.mkstemp(prefix=".planning_journal_", dir=folder)
    path = Path(name)
    try:
        with os.fdopen(fd, "wb") as output:
            output.write(data)
            output.flush()
            os.fsync(output.fileno())
        yield path
    finally:
        path.unlink(missing_ok=True)


def archive_journal(folder, previous, case_fd):
    archive = folder / "journal_history"
    archive.mkdir(mode=0o700, exist_ok=True)
    with open_directory(archive) as archive_fd:
        snapshots = []
        for entry in archive.iterdir():
            match = SNAPSHOT_NAME.fullmatch(entry.name)
            if match:
                snapshots.append((int(match[1]), entry))
        number, latest = max(snapshots, default=(0, None))
        if latest is None or read_file(latest) != previous:
            target = archive / f"session_{number + 1:03d}.md"
            with staged_file(archive, previous) as staged:
                os.link(staged, target)
        os.fsync(archive_fd)
    # The archive directory itself may have just been created.
    os.fsync(case_fd)


def write_journal(folder, expected, candidate, mode, *, partial=False):
    return store(folder, JOURNAL, expected, candidate, mode, partial)


def store(folder, filename, expected, candidate, mode=None, partial=False):
    if filename not in (JOURNAL, EXPORT):
        raise ValueError("Unbekanntes Schreibziel.")
    if not candidate.decode("utf-8").strip():
        raise ValueError("Leere Eingabe.")

    with open_directory(folder) as case_fd:
        fcntl.flock(case_fd, fcntl.LOCK_EX)
        previous = read_target(folder, filename)
        if fingerprint(previous) != expected and (partial or previous != candidate):
            raise ValueError("Dateistand hat sich geändert. Lies den Stand erneut.")
        if filename == JOURNAL:
            if partial:
                candidate = update(previous, candidate)
            else:
                history = parse_existing(previous)[1] if previous is not None else []
                _, events = parse(candidate, historical=len(history))
                if events[:len(history)] != history:
                    raise ValueError("Frühere Ereignisse dürfen nicht geändert oder entfernt werden.")
            if previous is not None and previous != candidate and mode not in ("archive", "continue"):
                raise ValueError("Für Änderungen ist --archive oder --continue erforderlich.")
        if previous == candidate:
            os.fsync(case_fd)
            return "unchanged"

        with staged_file(folder, candidate) as staged:
            if previous is None:
                os.link(staged, folder / filename)
            else:
                if filename == JOURNAL and mode == "archive":
                    archive_journal(folder, previous, case_fd)
                os.replace(staged, folder / filename)
        os.fsync(case_fd)
    return "written"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("export-hash").add_argument("case_folder", type=Path)
    export = commands.add_parser("export")
    export.add_argument("case_folder", type=Path)
    export.add_argument("--expected", required=True)
    reader = commands.add_parser("read")
    reader.add_argument("case_folder", type=Path)
    reader.add_argument("--summary", action="store_true")
    writer = commands.add_parser("write", aliases=["update"])
    writer.add_argument("case_folder", type=Path)
    writer.add_argument("--expected", required=True, help="SHA-256 from read, or missing")
    modes = writer.add_mutually_exclusive_group()
    modes.add_argument("--archive", dest="mode", action="store_const", const="archive",
                       help="Save a snapshot before the first change after resuming")
    modes.add_argument("--continue", dest="mode", action="store_const", const="continue",
                       help="Update within the same session without another snapshot")
    args = parser.parse_args()

    try:
        folder = args.case_folder.absolute()
        if args.command == "export-hash":
            with open_directory(folder):
                print(fingerprint(read_target(folder, EXPORT)))
        elif args.command == "export":
            print(store(folder, EXPORT, args.expected, sys.stdin.buffer.read()))
        elif args.command == "read":
            with open_directory(folder):
                data = read_target(folder)
            digest = fingerprint(data)
            if args.summary and data is not None:
                state, events = parse_existing(data)
                data = json.dumps({"state": state, "count": len(events)}, ensure_ascii=False).encode()
            sys.stdout.buffer.write(digest.encode("ascii") + b"\n")
            if data is not None:
                sys.stdout.buffer.write(data)
        else:
            print(write_journal(folder, args.expected, sys.stdin.buffer.read(), args.mode,
                                partial=args.command == "update"))
    except (OSError, ValueError, RecursionError) as error:
        parser.exit(1, f"Journal: {error}\n")


if __name__ == "__main__":
    main()
