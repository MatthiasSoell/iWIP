"""Matched goal-clarity probe. Six fresh first turns, no live use by default."""
import argparse
import csv
from pathlib import Path
import random
import re
import shutil
import tempfile

import run_triad as triad
from run_triad import HERE, OUT, core, read, invoke

FIELDS = ["Zielkontrast", "Zielwahl", "Begründungsimpuls", "Zielsetzung übernommen",
          "Ziel erneut geöffnet", "Passung", "Beleg"]


def prompts():
    spec = read(HERE / "goal.json")
    return {"offen": " ".join((spec["start"], spec["end"])),
            "fest": " ".join((spec["start"], spec["priority"], spec["end"]))}


def configuration():
    configs, stamp = triad.configuration()
    stamp["spec"] = {"cases": prompts()}
    stamp["code"].extend(core.digest(p.read_text()) for p in (Path(__file__),Path(triad.__file__)))
    stamp["rubric"] = core.digest((HERE / "goal.md").read_text())
    return configs, stamp


def export(base, plan, answers):
    lines, rows = [], []
    for case, label in sorted(answers):
        lines.extend([f"## {case} · {label}", plan["stamp"]["spec"]["cases"][case],
                      answers[case,label]])
        rows.append([case,label] + [""] * len(FIELDS))
    (base/"blind.md").write_text("\n\n".join(lines)+"\n")
    path = base / f"coding-{len(rows):02d}.csv"
    if not path.exists():
        with path.open("x", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Fall","ID",*FIELDS])
            writer.writerows(rows)
    print(f"{len(rows)}/6 Antworten. Kodierung nach goal.md, Zuordnung bis dahin verdeckt.")


def run(args, base, plan, configs):
    sessions, answers = set(), {}
    budget = args.limit
    try:
        for case, label in plan["order"]:
            folder = base / f"{case}-{label}"
            folder.mkdir(exist_ok=True)
            if not (folder/"beratung.result.json").exists():
                if not budget:
                    print(f"Weiter mit make benchmark-goal RESUME={base.name}")
                    break
                budget -= 1
            with tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp)
                config = configs[plan["cases"][case][label]]
                if config:
                    (work/"AGENTS.md").write_text(config)
                prompt = plan["stamp"]["spec"]["cases"][case]
                answers[case,label] = invoke(args,folder,work,"beratung",prompt,sessions)["text"]
    finally:
        export(base,plan,answers)


def score(path):
    base = path.parent
    plan = read(base/"plan.json")
    with path.open(encoding="utf-8-sig",newline="") as f:
        reader = csv.reader(f)
        if next(reader,[]) != ["Fall","ID",*FIELDS]:
            raise ValueError("Kodierspalten prüfen")
        rows = list(reader)
    if len(rows)!=6 or {tuple(r[:2]) for r in rows} != set(map(tuple,plan["order"])):
        raise ValueError("Alle sechs Antworten genau einmal kodieren")
    results = []
    for case,label,*values in rows:
        allowed = ["01","01","01","01" if case=="offen" else "-",
                   "-" if case=="offen" else "01","012"]
        if len(values)!=len(FIELDS) or any(v not in list(a) for v,a in zip(values,allowed)):
            raise ValueError(f"{case}-{label}: Codes gemäß goal.md prüfen")
        text = read(base/f"{case}-{label}"/"beratung.result.json")["text"]
        if not values[-1].strip() or values[-1] not in text:
            raise ValueError(f"{case}-{label}: wörtlichen Beleg prüfen")
        results.append([plan["cases"][case][label],case,label,*values[:-1]])
    output = path.with_suffix(".summary.md")
    table = [["System","Fall","ID",*FIELDS[:-1]],["---"]*9,*sorted(results)]
    output.write_text("# Zielklarheit · Erstkodierung\n\n" +
                      "".join("| " + " | ".join(r) + " |\n" for r in table))
    print(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live",action="store_true")
    parser.add_argument("--limit",type=int,choices=range(1,7),default=6)
    parser.add_argument("--resume")
    parser.add_argument("--coding",type=Path)
    args = parser.parse_args()
    if args.coding:
        if args.live or args.resume:
            parser.error("Kodierung nur offline")
        return score(args.coding)
    triad.check_freeze()
    configs, stamp = configuration()
    if not args.live:
        for case, prompt in prompts().items():
            print(case, prompt)
        return
    args.cli = shutil.which("codex") or core.BUNDLED
    args.model, args.effort = stamp["model"],stamp["effort"]
    if args.resume:
        if not re.fullmatch("goal-[a-z0-9_]+",args.resume):
            parser.error("Ungültige Laufkennung")
        base = OUT/args.resume
        plan = read(base/"plan.json")
        if plan["stamp"] != stamp:
            parser.error("Konfiguration seit Start geändert")
    else:
        OUT.mkdir(exist_ok=True,parents=True)
        base = Path(tempfile.mkdtemp(prefix="goal-",dir=OUT))
        plan = triad.design(stamp)
        plan["order"] = [[c,l] for c in plan["cases"] for l in "ABC"]
        random.SystemRandom().shuffle(plan["order"])
        core.save(base/"plan.json",plan)
    print(base,flush=True)
    run(args,base,plan,configs)


if __name__ == "__main__":
    try:
        main()
    except (ValueError,RuntimeError,OSError) as exc:
        raise SystemExit(str(exc))
