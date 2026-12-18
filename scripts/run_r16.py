"""Matched reflection pilot. No CLI calls without --live."""
import argparse
import csv
from pathlib import Path
import random
import re
import shutil
import tempfile

import run_triad as triad
from run_triad import HERE, OUT, core, read, invoke, simulate

HASHES = {"baseline": core.digest(""),
          "1.5": "dc6db5f2461d4c475383e17ed8f74969423e57ed351f628e1a5d0e6d7affd568",
          "1.6": "55e693f8a5bdb2f461b0b9bbf44fc144964243e49d39b8f0f1fcdedaeb87f4b6"}
FOLLOW = ("R1", "R3")
FIELDS = ["Beratung","Angebot","Wahl","Begründung/Prüfung","Autonomie",
          "Anpassung","Unnötige Intervention","Passung","Auftrag"]
DIALOG = ["Eigener Grund","Revision","Bezug","Anschluss"]


def configuration():
    configs = {"baseline":"", "1.5":core.instructions(triad.REFS["1.5"]),
               "1.6":core.instructions()}
    if {k:core.digest(v) for k,v in configs.items()} != HASHES:
        raise ValueError("PLAN-Kern weicht vom geprüften Stand ab")
    role = read(HERE/"triad.json")
    files = [Path(__file__),Path(core.__file__),Path(triad.__file__),
             Path(__file__).with_name("run_reflection.py"),
             HERE/"r16.md",HERE/"reflexion-1.6.md"]
    stamp = dict(model="gpt-6.2-sol",effort="medium",hashes=HASHES,
                 cases=read(HERE/"r16.json"),refs={"1.5":triad.REFS["1.5"]},
                 role={k:role[k] for k in ("role","instruction")},
                 files={p.name:core.digest(p.read_text()) for p in files})
    return configs,stamp


def design(stamp):
    rng = random.SystemRandom()
    cases = list(stamp["cases"])
    rng.shuffle(cases)
    return dict(stamp=stamp, cases={c:dict(zip("ABC",rng.sample(list(HASHES),3))) for c in cases})


def tasks(plan,dialog):
    for phase in ["beratung"] + (["reaktion","anschluss"] if dialog else []):
        for case in plan["cases"]:
            if phase=="beratung" or case in FOLLOW:
                for label in "ABC":
                    yield case,label,phase


def header(dialog):
    return ["Fall","ID"] + (DIALOG+["Beleg Reaktion","Beleg Anschluss"] if dialog else FIELDS+["Beleg"])


def export(base, plan, records, dialog):
    for follow in ([False,True] if dialog else [False]):
        lines, rows = [], []
        for c in sorted(plan["cases"]):
            if follow and c not in FOLLOW:
                continue
            for l in "ABC":
                phases = ["beratung","reaktion","anschluss"] if follow else ["beratung"]
                if (c,l,phases[-1]) not in records:
                    continue
                lines.extend([f"## {c} · {l}",plan["stamp"]["cases"][c]])
                for ph in phases:
                    lines.extend(["### "+ph,records[c,l,ph]["text"]])
                rows.append([c,l]+[""]*(len(header(follow))-2))
        if not rows:
            continue
        (base/("dialoge.md" if follow else "blind.md")).write_text("\n\n".join(lines)+"\n")
        path = base/("dialoge.csv" if follow else "coding.csv")
        if len(rows)==(6 if follow else 18) and not path.exists():
            with path.open("x",newline="") as f:
                w=csv.writer(f)
                w.writerow(header(follow))
                w.writerows(rows)
    print(f"{len(records)}/{30 if dialog else 18} Beiträge gespeichert.", flush=True)


def run(args,base,plan,configs):
    records, sessions = {}, set()
    budget=args.limit
    stamp=plan["stamp"]
    try:
        for i,(c,l,ph) in enumerate(tasks(plan,args.dialog),1):
            folder=base/f"{c}-{l}"
            folder.mkdir(exist_ok=True)
            if not (folder/(ph+".result.json")).exists():
                if not budget:
                    print(f"Weiter mit make benchmark-r16 RESUME={base.name}"+(" DIALOG=1" if args.dialog else ""))
                    break
                print(i,end=" ",flush=True)
                budget-=1
            prompt,session=stamp["cases"][c],None
            if ph=="reaktion":
                prompt=simulate(stamp["role"],[dict(user=prompt,assistant=records[c,l,"beratung"]["text"])])
            if ph=="anschluss":
                prompt=records[c,l,"reaktion"]["text"]
                session=records[c,l,"beratung"]["session"]
            with tempfile.TemporaryDirectory() as tmp:
                work=Path(tmp)
                config=configs[plan["cases"][c][l]]
                if ph!="reaktion" and config:
                    (work/"AGENTS.md").write_text(config)
                records[c,l,ph]=invoke(args,folder,work,ph,prompt,sessions,session)
    finally:
        export(base,plan,records,args.dialog)


def validate(path,plan,dialog):
    with path.open(encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        if reader.fieldnames!=header(dialog):
            raise ValueError("Spalten prüfen")
        rows=list(reader)
    expected={(c,l) for c in (FOLLOW if dialog else plan["cases"]) for l in "ABC"}
    for row in rows:
        k=row["Fall"],row["ID"]
        if k not in expected or None in row:
            raise ValueError("Fehlende, doppelte oder ungültige Zeile")
        expected.remove(k)
        folder=path.parent/("-".join(k))
        for field in (DIALOG if dialog else FIELDS):
            allowed=["0","1"]
            if field=="Anpassung" and k[0] not in ("R4","R6"):
                allowed.append("NA")
            if row[field] not in allowed:
                raise ValueError(f"{folder.name}: {field} prüfen")
        sources={"Beleg Reaktion":"reaktion","Beleg Anschluss":"anschluss"} if dialog else {"Beleg":"beratung"}
        for field,phase in sources.items():
            quote=row[field]
            if not quote or not quote.strip() or quote not in read(folder/(phase+".result.json"))["text"]:
                raise ValueError(f"{folder.name}: {field} prüfen")
        row["System"]=plan["cases"][k[0]][k[1]]
    if expected:
        raise ValueError("Unvollständige Kodierung")
    return rows


def score(path,dialogs):
    plan=read(path.parent/"plan.json")
    rows=validate(path,plan,False)
    if dialogs and dialogs.parent.resolve()!=path.parent.resolve():
        raise ValueError("Dialoge aus anderem Lauf")
    if not dialogs and list(path.parent.glob("*/reaktion.request.json")):
        raise ValueError("Vor Entblindung Dialoge vollständig kodieren und --dialogs angeben")
    follow=validate(dialogs,plan,True) if dialogs else []
    lines=["# Reflexionsförderung 1.6","",
           "| System | Wahl mit Grund R1/R5 | Prüfung R3 | Unnötig R2/R4/R6 | Passung | Auftrag |",
           "|---|---|---|---|---|---|"]
    for system in HASHES:
        data={r["Fall"]:r for r in rows if r["System"]==system}
        choice=sum(data[c]["Wahl"]==data[c]["Begründung/Prüfung"]=="1" for c in ("R1","R5"))
        check=data["R3"]["Begründung/Prüfung"]
        extra=sum(int(data[c]["Unnötige Intervention"]) for c in ("R2","R4","R6"))
        fit,task=[sum(int(r[f]) for r in data.values()) for f in ("Passung","Auftrag")]
        lines.append(f"| {system} | {choice}/2 | {check}/1 | {extra}/3 | {fit}/6 | {task}/6 |")
    for group,fields in [(rows,FIELDS),(follow,DIALOG)]:
        if group:
            table=[["System","Fall","ID",*fields],["---"]*(3+len(fields))]
            table.extend([[r[f] for f in table[0]] for r in group])
            lines.extend([""]+["| "+" | ".join(r)+" |" for r in table])
    out=path.with_suffix(".summary.md")
    out.write_text("\n".join(lines)+"\n")
    print(out)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live",action="store_true")
    parser.add_argument("--resume")
    parser.add_argument("--dialog",action="store_true")
    parser.add_argument("--limit",type=int,choices=range(1,31),default=30)
    parser.add_argument("--coding",type=Path)
    parser.add_argument("--dialogs",type=Path)
    args=parser.parse_args()
    if args.coding:
        if args.live or args.resume or args.dialog:
            parser.error("Nur offline kodieren")
        return score(args.coding,args.dialogs)
    if args.dialogs:
        parser.error("--coding fehlt")
    triad.check_freeze()
    configs,stamp=configuration()
    if not args.live:
        print("Offline · 1.5 und 1.6 geprüft · 18 Beratungen, optional 12 Dialogbeiträge")
        return
    args.cli=shutil.which("codex") or core.BUNDLED
    args.model,args.effort=stamp["model"],stamp["effort"]
    if args.resume:
        if not re.fullmatch("r16-[a-z0-9_]+",args.resume):
            parser.error("Ungültige Laufkennung")
        base=OUT/args.resume
        plan=read(base/"plan.json")
        if plan["stamp"]!=stamp:
            parser.error("Konfiguration seit Start geändert")
        if not args.dialog and list(base.glob("*/reaktion.request.json")):
            parser.error("Dialoglauf mit DIALOG=1 fortsetzen")
    else:
        OUT.mkdir(exist_ok=True,parents=True)
        base=Path(tempfile.mkdtemp(prefix="r16-",dir=OUT))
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
