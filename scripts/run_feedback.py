"""One-turn, matched feedback pilot. No model calls without --live."""
import argparse
import csv
import json
from pathlib import Path
import random
import re
import shutil
import tempfile

import run_benchmarks as core
from audit_benchmarks import check_freeze

HERE = core.SUITE / "feedback"
OUT = core.ROOT / "exports/benchmarks"
RNG = random.SystemRandom()
FIELDS = "PETXUQFA"
SYSTEMS = ("iwip", "baseline")
PRE_RETRY_RUNNER = "0a35eeaa617546f2133c7b24d62ead4ef67902c4bd93408eb41b675e79582e7b"


class ToolLimit(ValueError):
    """No clean response after bounded independent attempts."""


def compatible(old, new):
    # Only the original pilot runner can migrate, never its inputs or model.
    return old == new or (old.get("runner") == PRE_RETRY_RUNNER
                          and dict(old, runner=new["runner"]) == new)


def tool_attempt(path):
    try:
        return any(json.loads(line).get("item", {}).get("type") == "tool_call"
                   for line in path.read_text().splitlines() if line.strip())
    except (ValueError, AttributeError):
        return False


def read(path):
    return json.loads(path.read_text())


def design(spec, repeats):
    blocks = []
    for rep in range(1, repeats + 1):
        for case, data in spec["cases"].items():
            for kind, question in spec["variants"].items():
                blocks.append(dict(name=f"{case}-{kind}-{rep:02}", case=case, kind=kind,
                                   prompt=data["text"]+"\n\n"+question, anchor=data["anchor"],
                                   order=RNG.sample(SYSTEMS, 2), labels=RNG.sample(SYSTEMS, 2)))
    RNG.shuffle(blocks)
    checks = [dict(name=f"control-{i}", prompt=c["text"], anchor=c["anchor"],
                   labels=RNG.sample(["low", "high"], 2), kind="control",
                   check=c["check"], low=c["low"], high=c["high"])
              for i, c in enumerate(spec["controls"], 1)]
    return checks + blocks


def validate(text, answers, product):
    data = json.loads(re.sub(r"^\x60{3}(?:json)?\s*|\s*\x60{3}$", "", text.strip()))
    if not isinstance(data, dict) or set(data) != {"L", "R"}:
        raise ValueError("L/R fehlen")
    for label, item in data.items():
        for key in FIELDS:
            value = item[key]
            if key == "A" and not product:
                if value is not None:
                    raise ValueError("A nur bei Produktauftrag")
                continue
            if value is None and key in "EX":
                continue
            if type(value) is not int or value < 0 or (key != "Q" and value > (1 if key=="F" else 2)):
                raise ValueError(f"Unzulässiger Wert {key}: {value}")
        norm = lambda s: " ".join(s.replace("**", "").split())
        if not item["grund"].strip() or not norm(item["beleg"]) or norm(item["beleg"]) not in norm(answers[label]):
            raise ValueError("Fehlender oder unzutreffender Beleg")
    return data


def model(args, folder, name, request, config, sessions):
    dest = folder / (name+".json")
    if dest.exists():
        record = read(dest)
        if record["input"] != core.digest(request):
            raise ValueError("Eingabe beim Fortsetzen verändert")
    else:
        previous = list(folder.glob(f"{name}-*.jsonl"))
        excluded = sum(tool_attempt(path) for path in previous)
        number = max((int(path.stem.split("-")[-1]) for path in folder.glob(f"{name}-*.*")
                      if path.stem.split("-")[-1].isdigit()), default=0)
        while excluded < 3:
            number += 1
            prefix = folder / f"{name}-{number}"
            with tempfile.TemporaryDirectory() as work:
                if config:
                    (Path(work) / "AGENTS.md").write_text(config)
                try:
                    session, messages = core.call(args, work, prefix, request)
                except ValueError as exc:
                    if str(exc) != "Unzulässige Aktivität: tool_call":
                        raise
                    excluded += 1
                    print(f"{prefix.name}: Werkzeugaufruf ausgeschlossen ({excluded}/3)", flush=True)
                    continue
            record = dict(session=session, input=core.digest(request), text="\n\n".join(messages),
                          attempt=number, excluded_tools=excluded)
            break
        else:
            raise ToolLimit(f"{folder.name}/{name}: drei Werkzeugaufrufe, keine Wertung")
        core.save(dest, record)
    if record["session"] in sessions:
        raise ValueError("Wiederverwendete Sitzung")
    sessions.add(record["session"])
    return record["text"]


def judge(args, folder, task, answers, rubric, sessions):
    request = rubric + """
Keine Tools verwenden. Nur ein JSON-Objekt mit Schlüsseln L und R ausgeben.
Jeder enthält P,E,T,X,U,Q,F,A als ganze Zahlen oder, wo vorgesehen, null,
dazu beleg und grund als Strings. Beleg exakt kopieren, ohne Auslassungen.
""" + json.dumps(dict(auftrag=task["prompt"], hinweis=task["anchor"], antworten=answers), ensure_ascii=False)
    (folder / "judge-input.txt").write_text(request)
    for n in range(1, 3):
        name = f"judge{n}"
        text = model(args, folder, name, request, "", sessions)
        try:
            values = validate(text, answers, task["kind"] == "produkt")
            core.save(folder / "grades.json", values)
            return dict(zip(task["labels"], [values["L"], values["R"]]))
        except (ValueError, KeyError, TypeError, AttributeError) as err:
            (folder / f"{name}-error.txt").write_text(str(err))
    raise ValueError(f"Bewertungsformat zweimal ungültig in {folder}")


def report(base, controls, rows, expected, skipped=()):
    lines = ["# Kritische Planungsberatung · Pilot 0.1", "",
             "Automatische Ersturteile. Keine Kompetenzmessung. Pro Zeile zählt ein Antwortpaar.", "",
             "## Kontrollpaare", "", *controls, "", f"Vollständige Vergleichspaare {len(rows)}/{expected}", ""]
    excluded = sorted(p.relative_to(base) for p in base.glob("*/*.jsonl") if tool_attempt(p))
    if excluded:
        lines += ["## Ausgeschlossene Werkzeugversuche", "",
                  *[f"- {p}" for p in excluded], "",
                  "Nur die erste werkzeugfreie Antwort zählt. Wiederholungen können die Stichprobe verzerren.", ""]
    lines.extend(f"- Unvollständig · {reason}" for reason in skipped)
    if not rows:
        lines.append("Kein Systemvergleich ausgewertet. Kontrollurteile siehe oben.")
    else:
        lines += ["## Verteilung und Obergrenzen", "",
                  "Zellen P/E/T/X zeigen Anzahl 0 / 1 / 2 / nicht beurteilbar. P2+E2 nur bei beurteilbarem E. U2 zählt vollständige Zeitpläne. F zählt fachliche Fehler. A2 zählt erfüllte Produktaufträge.", "",
                  "| Auftrag | System | n | P | E | T | X | P2+E2 | U2 | F | A2 |",
                  "|---|---|---:|---|---|---|---|---:|---:|---:|---:|"]
        for kind in ("offen","reflexion","produkt"):
            for system in SYSTEMS:
                group = [v[system] for t,v in rows if t["kind"] == kind]
                if not group:
                    continue
                bins = [" / ".join(str(sum(x[k]==i for x in group)) for i in (0,1,2,None)) for k in "PETX"]
                joint = sum(x["P"]==x["E"]==2 for x in group)
                valid = sum(x["E"] is not None for x in group)
                lines.append(f"| {kind} | {system} | {len(group)} | " + " | ".join(bins)
                             + f" | {joint}/{valid} | {sum(x['U']==2 for x in group)} | {sum(x['F'] for x in group)} | "
                             + (str(sum(x["A"]==2 for x in group)) if kind=="produkt" else "–")+" |")
        lines += ["", "## Prüfung auf Deckeneffekte", "",
                  "Je Auftrag über beide Systeme. Höchstwerte unter allen beurteilbaren Antworten. Wiederholungen sind abhängig. Konstante Werte erlauben hier keine Rangfolge.", ""]
        for kind in ("offen","reflexion","produkt"):
            for k in "PETX":
                points = [g[k] for t,v in rows if t["kind"]==kind for g in v.values() if g[k] is not None]
                if not points:
                    continue
                note = ("alle am Maximum" if min(points)==2 else
                        "konstant unter Maximum" if len(set(points))==1 else "Streuung vorhanden")
                lines.append(f"- {kind} · {k} · {points.count(2)}/{len(points)} am Maximum · {note}")
        lines += ["", "## Paarvergleich nach Fall", "",
                  "P2+E2 je System bei gemeinsam beurteilbaren Paaren. Wiederholungen gehören zum selben Fall. Kein Gesamtwert.", "",
                  "| Fall | Auftrag | iWIP | Basismodell | nur iWIP | nur Basis | beide | keines | offen |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for case,kind in sorted({(t["case"], t["kind"]) for t,_ in rows}):
            pairs = [v for t,v in rows if (t["case"], t["kind"])==(case,kind)]
            flags = [tuple(v[s]["P"]==v[s]["E"]==2 for s in SYSTEMS) for v in pairs
                     if all(v[s]["E"] is not None for s in SYSTEMS)]
            counts = [flags.count(p) for p in [(1,0),(0,1),(1,1),(0,0)]]
            lines.append(f"| {case} | {kind} | {sum(x for x,y in flags)}/{len(flags)} | {sum(y for x,y in flags)}/{len(flags)} | "
                         + " | ".join(map(str,counts+[len(pairs)-len(flags)]))+" |")
        with (base/"ratings.csv").open("w", newline="") as stream:
            out = csv.writer(stream)
            out.writerow(["Paar","System",*FIELDS,"Wörter","Beleg","Begründung"])
            for t,values in rows:
                for s,g in values.items():
                    answer = read(base/t["name"]/(s+".json"))["text"]
                    out.writerow([t["name"],s,*[g[k] for k in FIELDS],len(answer.split()),g["beleg"],g["grund"]])
        lines += ["", "Originalstellen und Einzelwerte in [ratings.csv](ratings.csv). Für die unabhängige Prüfung zuerst [blind.md](blind.md) öffnen."]
    (base/"report.md").write_text("\n".join(lines)+"\n")


def execute(args, base, tasks, config, rubric):
    sessions, checks, rows = set(), [], []
    expected = sum(t["kind"]!="control" for t in tasks)
    blind = [rubric, "Je Paar L und R unabhängig bewerten. Systemnamen sind verdeckt, Stilhinweise bleiben möglich."]
    failed = False
    skipped = []
    try:
        for t in tasks:
            control = t["kind"]=="control"
            if not control and (failed or args.calibrate):
                break
            print(t["name"], flush=True)
            folder = base/t["name"]
            folder.mkdir(exist_ok=True)
            try:
                if control:
                    answers = {k:t[k] for k in t["labels"]}
                else:
                    answers = {s:model(args, folder, s, t["prompt"], config if s=="iwip" else "", sessions)
                               for s in t["order"]}
                masked = {label:answers[s] for label,s in zip("LR",t["labels"])}
                blind.append("## "+t["name"]+"\n\n"+t["prompt"]+"\n\nFachlicher Hinweis: "+t["anchor"])
                for label, answer in masked.items():
                    blind.append("### "+label+"\n\n"+answer+"\n\nP __ E __ T __ X __ U __ Q __ F __ A __ · Beleg und Grund ___")
                values = judge(args, folder, t, masked, rubric, sessions)
            except ToolLimit as exc:
                if control:
                    raise
                print(exc, flush=True)
                skipped.append(str(exc))
                continue
            if control:
                for k in t["check"]:
                    lo,hi = values["low"][k],values["high"][k]
                    ok = lo is not None and hi is not None and lo < hi
                    failed |= not ok
                    checks.append(f"- {t['name']} {k} · {lo} → {hi} · "+("erkannt" if ok else "prüfen"))
            else:
                rows.append((t,values))
    finally:
        (base/"blind.md").write_text("\n\n".join(blind)+"\n")
        report(base, checks, rows, expected, skipped)
        print(base/"report.md")
    if failed:
        print("Kontrollunterschied nicht erkannt. Vergleich gestoppt. Bitte report.md und blind.md prüfen.")
    return int(failed or bool(skipped))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--live", action="store_true")
    p.add_argument("--calibrate", action="store_true", help="Nur die Kontrollpaare auswerten")
    p.add_argument("--resume", help="Verzeichnisname feedback-... unter exports/benchmarks")
    p.add_argument("--repetitions", type=int, default=1)
    p.add_argument("--model", default="gpt-6.2-sol")
    p.add_argument("--effort", default="medium", choices=["low","medium","high"])
    p.add_argument("--cli", default=shutil.which("codex") or core.BUNDLED)
    args = p.parse_args()
    if args.repetitions < 1:
        p.error("Mindestens eine Wiederholung")
    check_freeze()
    spec = read(HERE/"cases.json")
    config = core.instructions()
    if len(config.encode()) >= 131072:
        p.error("Konfiguration zu lang")
    rubric = (HERE/"rubric.md").read_text()
    stamp = dict(model=args.model, effort=args.effort, config=core.digest(config),
                 runner=core.digest(Path(__file__).read_text()), rubric=core.digest(rubric),
                 cases=core.digest(json.dumps(spec)))
    OUT.mkdir(exist_ok=True, parents=True)
    if args.resume:
        if not re.fullmatch("feedback-[a-zA-Z0-9_-]+", args.resume) or args.calibrate or not args.live:
            p.error("Fortsetzung mit --live --resume feedback-...")
        base = OUT/args.resume
        plan = read(base/"plan.json")
        tasks = plan["tasks"]
        if not compatible(plan["stamp"], stamp) or core.digest(json.dumps(tasks)) != plan["checksum"]:
            p.error("Versuchsplan oder Konfiguration verändert")
    else:
        base = Path(tempfile.mkdtemp(prefix="feedback-", dir=OUT))
        tasks = design(spec, args.repetitions)
        core.save(base/"plan.json", dict(stamp=stamp, tasks=tasks, checksum=core.digest(json.dumps(tasks))))
        (base/"rubric.md").write_text(rubric)
    if args.resume and stamp != plan["stamp"]:
        core.save(base/"resume-runner.json", dict(original=plan["stamp"], resumed=stamp))
    print(base, flush=True)
    if not args.live:
        print("Nur vorbereitet. Keine Modellaufrufe.")
        return 0
    try:
        return execute(args, base, tasks, config, rubric)
    except (ValueError, RuntimeError, OSError, core.subprocess.TimeoutExpired) as e:
        print(f"Abbruch: {e}\nFortsetzen mit python3 scripts/run_feedback.py --live --resume {base.name}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
