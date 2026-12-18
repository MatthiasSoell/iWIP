"""Paired H09b reflection pilot. No live calls by default."""
import argparse
import csv
import json
from pathlib import Path
import random
import re
import shutil
import subprocess
import tempfile

import run_benchmarks as core
from audit_benchmarks import check_freeze
from run_feedback import HERE, OUT, SYSTEMS, read

SPEC = HERE / "reflection.json"
FIXED = {1, 5, 11, 17, 20}
CODES = {
    "KI": "Problem Reflexionsimpuls Entscheidungsfrage Begründungsfrage Alternativen Folgen Übernahme Transfer",
    "Lehrperson": "Initiative Entscheidung Begründung Abwägung Revision Prüfung Übernahme Delegation Reflexion Selbstreflexion",
    "Interaktion": "Bezug",
}


def cost(turns):
    return 2 * (2 * turns - sum(i <= turns for i in FIXED))


def simulate(spec, history):
    # No condition, scoring hints, turn labels or future events for the simulator.
    context = [{k: row[k] for k in ("user", "assistant")} for row in history]
    return spec["role"] + "\n" + spec["instruction"] + "\n" + json.dumps(context, ensure_ascii=False)


def invoke(args, folder, work, name, prompt, sessions, session=None):
    prefix = folder / name
    path = prefix.with_suffix(".result.json")
    request = prefix.with_suffix(".request.json")
    data = dict(prompt=prompt, session=session)
    if path.exists():
        if read(request) != data:
            raise ValueError("Gespeicherte Eingabe weicht ab")
        rec = read(path)
    else:
        if request.exists():
            raise ValueError(f"{prefix} bereits versucht. Keine automatische Wiederholung.")
        with request.open("x") as f:
            json.dump(data, f, ensure_ascii=False)
        print(folder.name, name, flush=True)
        sid, messages = core.call(args, work, prefix, prompt, session)
        rec = dict(session=sid, text="\n\n".join(messages))
        core.save(path, rec)
    if session is None:
        if rec["session"] in sessions:
            raise ValueError("Sitzung wiederverwendet")
        sessions.add(rec["session"])
    elif session != rec["session"]:
        raise ValueError("Sitzungswechsel")
    return rec


def export(base, plan, logs, status):
    # A new template for each stage. Never overwrite completed coding.
    lengths = [len(logs[s]) for s in plan["order"]]
    template = base / ("coding-%02d-%02d.csv" % tuple(lengths))
    lines = []
    entries = []
    for label, s in zip("AB", plan["order"]):
        history = logs[s]
        lines.append(f"# Gespräch {label}")
        for row in history:
            i = row["turn"]
            lines.append(f"## {i} · {row['origin']}\n\n{row['user']}\n\n### Beratung\n\n{row['assistant']}")
            entries.append([label, "KI", i, "", "", "", ""])
            if i not in FIXED:
                entries.append([label, "Lehrperson", i, "", "", "", ""])
                entries.append([label, "Interaktion", i-1, i, "", "", ""])
    if not template.exists():
        with template.open("x", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Gespräch","Ebene","Zug","Folgezug","Codes","Beleg","Folgebeleg"])
            writer.writerows(entries)
    (base/"blind.md").write_text("\n\n".join(lines)+"\n")
    used = len(list(base.glob("*/*.request.json")))
    common = min(lengths)
    report = ["# H09b · Reflexionsaktivierung", "", status, "",
              f"Reservierte Aufrufe {used}/70. Vergleichbar vollständig bis Zug {common}.",
              f"Freie Reaktionen je System im gemeinsamen Abschnitt: {common - sum(i<=common for i in FIXED)}.",
              "", "Feste Nutzerzüge sind keine beobachteten Entscheidungen der Lehrperson.",
              f"[Gespräche](blind.md) · [Kodierbogen]({template.name})", "",
              "Die Zuordnung A/B steht in plan.json unter order. Keine automatische inhaltliche Bewertung."]
    (base/"report.md").write_text("\n".join(report)+"\n")


def execute(args, base, plan, spec, config):
    logs = {s: [] for s in SYSTEMS}
    sessions, advisors = set(), {}
    status = "unterbrochen"
    try:
        with tempfile.TemporaryDirectory() as tmp:
            for s in SYSTEMS:
                (base/s).mkdir(exist_ok=True)
                (Path(tmp)/s).mkdir()
            (Path(tmp)/"iwip/AGENTS.md").write_text(config)
            for i in range(1, args.turns+1):
                for s in plan["order"]:
                    history, folder = logs[s], base/s
                    prompt = spec["events"].get(str(i))
                    if prompt is None:
                        with tempfile.TemporaryDirectory() as empty:
                            msg = invoke(args, folder, empty, f"{i:02}-novice",
                                         simulate(spec,history), sessions)
                        prompt = msg["text"]
                    response = invoke(args,folder,Path(tmp)/s,f"{i:02}-advisor",
                                      prompt,sessions,advisors.get(s))
                    advisors[s] = response["session"]
                    history.append(dict(turn=i,user=prompt,assistant=response["text"],
                                        origin="fest" if i in FIXED else "simuliert"))
                    core.save(folder/"dialog.json",history)
        status = "Abgeschlossen" if args.turns == 20 else "Paarweise Etappe abgeschlossen"
        return 0
    except (ValueError, OSError, RuntimeError, subprocess.TimeoutExpired, KeyboardInterrupt) as e:
        status = "Angehalten · " + (str(e) or "manuell")
        print(status)
        return 1
    finally:
        export(base,plan,logs,status)
        print(base/"report.md")


def summarize(base, plan, template):
    """Count only completed, evidenced codings. No inference from mere adjacency."""
    from collections import Counter
    dialogs = {l:read(base/s/"dialog.json") for l,s in zip("AB",plan["order"])}
    common = min(map(len, dialogs.values()))
    counts, tagged = Counter(), {}
    with template.open(newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            label, level, turn = row["Gespräch"], row["Ebene"], int(row["Zug"])
            key = label,level,turn
            if key in tagged or level not in CODES or turn<1 or turn>len(dialogs[label]):
                raise ValueError(f"Ungültige Zeile {key}")
            codes = row["Codes"].split()
            if not codes:
                continue
            if codes == ["0"]:
                codes = []
            if not set(codes).issubset(CODES[level].split()):
                raise ValueError(f"Unbekannter Code {key}")
            if level=="Lehrperson" and turn in FIXED:
                raise ValueError("Vorgegebener Zug ist kein freier Beitrag")
            if level=="Interaktion":
                if int(row["Folgezug"])!=turn+1 or turn+1 in FIXED or turn>=len(dialogs[label]):
                    raise ValueError("Ungültiges Zugpaar")
                if codes and (not row["Folgebeleg"].strip() or
                              row["Folgebeleg"] not in dialogs[label][turn]["user"]):
                    raise ValueError("Folgebeleg fehlt")
            field = "user" if level=="Lehrperson" else "assistant"
            if codes and (not row["Beleg"].strip() or row["Beleg"] not in dialogs[label][turn-1][field]):
                raise ValueError(f"Beleg fehlt {key}")
            if turn + (level=="Interaktion") <= common:
                tagged[key] = set(codes)
                counts.update((label,level,c) for c in set(codes))
    lines = ["# Nachgelagerte Kodierung", "", f"Gemeinsamer Stand bis Zug {common}. Leer gelassene Zeilen bleiben offen.",
             "", "| Gespräch | Ebene | Merkmal | Treffer | kodiert | möglich |", "|---|---|---|---:|---:|---:|"]
    for l in dialogs:
        for level, fields in CODES.items():
            n = sum(k[:2]==(l,level) for k in tagged)
            possible = common if level=="KI" else sum(i not in FIXED for i in range(1,common+1))
            for code in fields.split():
                lines.append(f"| {l} | {level} | {code} | {counts[l,level,code]} | {n} | {possible} |")
    lines += ["", "## Direkt anschließende freie Reaktionen", "",
              "Nur vollständig kodierte Dreiergruppen. Bezug setzt beide Belege voraus. Keine Kausalaussage.", ""]
    for l in dialogs:
        for i in range(1,common):
            keys = [(l,"KI",i),(l,"Interaktion",i),(l,"Lehrperson",i+1)]
            if all(k in tagged for k in keys):
                seq = [" / ".join(sorted(tagged[k])) or "0" for k in keys]
                lines.append(f"- {l} {i} → {i+1} · " + " → ".join(seq))
    path = template.with_suffix(".summary.md")
    path.write_text("\n".join(lines)+"\n")
    print(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--turns", type=int, default=4, choices=range(1,21))
    parser.add_argument("--resume")
    parser.add_argument("--coding",type=Path)
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    if args.coding:
        if args.live or args.resume:
            parser.error("Kodierung nur offline")
        base = args.coding.resolve().parent
        summarize(base, read(base/"plan.json"), args.coding.resolve())
        return 0
    args.cli = shutil.which("codex") or core.BUNDLED
    args.model, args.effort = "gpt-6.2-sol", "medium"
    check_freeze()
    spec, config = read(SPEC), core.instructions()
    if set(spec["events"]) != {str(i) for i in FIXED} or len(config.encode()) >= 131072:
        parser.error("Ereignisse oder Kern prüfen")
    stamp = dict(model=args.model, effort=args.effort, config=core.digest(config),
                 role=core.digest(SPEC.read_text()), runner=core.digest(Path(__file__).read_text()))
    OUT.mkdir(parents=True,exist_ok=True)
    if args.resume:
        if not re.fullmatch(r"reflection-[a-zA-Z0-9_-]+",args.resume):
            parser.error("Unpassender Laufname")
        base = OUT/args.resume
        plan = read(base/"plan.json")
        if plan["stamp"] != stamp or sorted(plan["order"]) != sorted(SYSTEMS):
            parser.error("Versuchsplan oder Konfiguration verändert")
        if any(int(p.name[:2]) > args.turns for p in base.glob("*/*.request.json")):
            parser.error("Ziel liegt vor dem erreichten Stand")
    else:
        base = Path(tempfile.mkdtemp(prefix="reflection-",dir=OUT))
        plan = dict(stamp=stamp, order=random.SystemRandom().sample(SYSTEMS,2), spec=spec)
        core.save(base/"plan.json",plan)
    print(base, flush=True)
    print("Aufrufe bis einschließlich Zielzug, kumulativ:",cost(args.turns))
    if args.live:
        return execute(args,base,plan,spec,config)
    print("Nur vorbereitet. Keine Modellaufrufe.")
    return 0


if __name__=="__main__":
    raise SystemExit(main())
