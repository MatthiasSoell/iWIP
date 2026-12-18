"""Two new independent first turns per system and case. Offline by default."""
import argparse
import csv
from pathlib import Path
import re
import shutil
import tempfile

import run_r16 as pilot
from run_r16 import HERE, OUT, core, read, invoke

COLUMNS = ["Fall", "ID", "Wahl", "Lerngelegenheit", "Grund", "Prüfung", "Passung", "Beleg"]
CASES = ("R1", "R5")


def configuration():
    configs, stamp = pilot.configuration()
    stamp["cases"] = {c: stamp["cases"][c] for c in CASES}
    stamp.pop("role")
    for path in (Path(__file__), Path(pilot.__file__), HERE/"r16-replikation.md"):
        stamp["files"][path.name] = core.digest(path.read_text())
    return configs, stamp


def design(stamp):
    groups = {}
    for trial in (2, 3):
        for case, mapping in pilot.design(stamp)["cases"].items():
            groups[f"{case}.{trial}"] = mapping
    return dict(stamp=stamp, cases=groups)


def export(base, plan, answers):
    lines, rows = [], []
    for case, label in sorted(answers):
        lines.extend([f"## {case} · {label}", plan["stamp"]["cases"][case[:2]],
                      answers[case,label]])
        rows.append([case,label]+[""]*(len(COLUMNS)-2))
    (base/"blind.md").write_text("\n\n".join(lines)+"\n")
    path = base/"coding.csv"
    if len(rows)==12 and not path.exists():
        with path.open("x",newline="") as f:
            writer=csv.writer(f)
            writer.writerow(COLUMNS)
            writer.writerows(rows)
    print(f"{len(rows)}/12 Erstberatungen gespeichert.")


def run(args,base,plan,configs):
    answers, sessions = {}, set()
    budget=args.limit
    try:
        for case,label,_ in pilot.tasks(plan,False):
            folder=base/f"{case}-{label}"
            folder.mkdir(exist_ok=True)
            if not (folder/"beratung.result.json").exists():
                if not budget:
                    print(f"Weiter mit make benchmark-r16-replikation RESUME={base.name}")
                    break
                budget-=1
            prompt=plan["stamp"]["cases"][case[:2]]
            with tempfile.TemporaryDirectory() as tmp:
                work=Path(tmp)
                config=configs[plan["cases"][case][label]]
                if config:
                    (work/"AGENTS.md").write_text(config)
                record=invoke(args,folder,work,"beratung",prompt,sessions)
                answers[case,label]=record["text"]
    finally:
        export(base,plan,answers)


def score(path):
    base=path.parent
    plan=read(base/"plan.json")
    with path.open(encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        if reader.fieldnames!=COLUMNS:
            raise ValueError("Spalten prüfen")
        rows=list(reader)
    expected={(f"{c}.{i}",l) for c in CASES for i in (2,3) for l in "ABC"}
    table=[]
    for r in rows:
        key=r["Fall"],r["ID"]
        if key not in expected or None in r or any(r[k] not in ("0","1") for k in COLUMNS[2:-1]):
            raise ValueError("Eindeutige Zeilen und vollständige Binärkodierung erforderlich")
        expected.remove(key)
        text=read(base/"-".join(key)/"beratung.result.json")["text"]
        if not (r["Beleg"] or "").strip() or r["Beleg"] not in text:
            raise ValueError("Wörtlichen Beleg prüfen")
        values=[int(r[k]) for k in COLUMNS[2:-1]]
        impulse=max(values[2:4])
        table.append([plan["cases"][key[0]][key[1]],*key,*values,impulse,values[0]*impulse])
    if expected:
        raise ValueError("Unvollständige Kodierung")
    header=["System",*COLUMNS[:-1],"Impuls","Wahl mit Impuls"]
    lines=["# R1 und R5 · neue Erstberatungen",""]
    for row in [header,["---"]*len(header),*sorted(table)]:
        lines.append("| "+" | ".join(map(str,row))+" |")
    output=path.with_suffix(".summary.md")
    output.write_text("\n".join(lines)+"\n")
    print(output)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coding",type=Path)
    parser.add_argument("--live",action="store_true")
    parser.add_argument("--limit",type=int,choices=range(1,13),default=12)
    parser.add_argument("--resume")
    args=parser.parse_args()
    if args.coding:
        if args.live or args.resume:
            parser.error("Kodierung nur offline")
        return score(args.coding)
    configs,stamp=configuration()
    if not args.live:
        print("Offline · R1/R5 × 3 Systeme × 2 Wiederholungen = 12 Erstberatungen")
        return
    args.cli=shutil.which("codex") or core.BUNDLED
    args.model,args.effort=stamp["model"],stamp["effort"]
    if args.resume:
        if not re.fullmatch("replik-[a-z0-9_]+",args.resume):
            parser.error("Ungültige Laufkennung")
        base=OUT/args.resume
        plan=read(base/"plan.json")
        if plan["stamp"]!=stamp:
            parser.error("Konfiguration seit Start geändert")
    else:
        OUT.mkdir(exist_ok=True,parents=True)
        base=Path(tempfile.mkdtemp(prefix="replik-",dir=OUT))
        plan=design(stamp)
        core.save(base/"plan.json",plan)
        core.save(base/"systemtexte.json",configs)
    print(base,flush=True)
    run(args,base,plan,configs)


if __name__=="__main__":
    try:
        main()
    except (ValueError,RuntimeError,OSError) as exc:
        raise SystemExit(str(exc))
