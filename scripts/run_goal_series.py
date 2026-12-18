"""Two matched replications, one transfer pair, six preselected dialogues."""
import argparse
import csv
from pathlib import Path
import random
import re
import shutil
import tempfile

import run_goal as goal
from run_goal import HERE, OUT, core, read, invoke

BLOCKS = ("L2", "L3", "M1")
FOLLOW = ("L2", "M1")


def configuration():
    configs, stamp = goal.configuration()
    spec = read(HERE / "goal-series.json")
    stamp["transfer"] = {"offen": " ".join((spec["start"],spec["end"])),
                         "fest": " ".join((spec["start"],spec["priority"],spec["end"]))}
    stamp["series"] = [core.digest(p.read_text()) for p in
                       (Path(__file__), HERE / "goal-series.md")]
    role = read(HERE / "triad.json")
    stamp["simulation"] = {k:role[k] for k in ("role","instruction")}
    return configs, stamp


def design(stamp):
    plans = {}
    for block in BLOCKS:
        spec = {"cases":stamp["transfer"]} if block=="M1" else stamp["spec"]
        plan = goal.triad.design(dict(stamp,spec=spec))
        plan["order"] = [[c,l] for c in plan["cases"] for l in "ABC"]
        random.SystemRandom().shuffle(plan["order"])
        plans[block] = plan
    return plans


def schedule(plans):
    for block in BLOCKS:
        for case,label in plans[block]["order"]:
            yield block,case,label,"beratung"
    for phase in ("reaktion","anschluss"):
        for block in FOLLOW:
            for case,label in plans[block]["order"]:
                if case=="offen":
                    yield block,case,label,phase


def export(base,plans,records):
    for block,plan in plans.items():
        answers = {(c,l):v["text"] for (b,c,l,p),v in records.items()
                   if b==block and p=="beratung"}
        if answers:
            goal.export(base/block,plan,answers)
    lines, rows = [], []
    for block in FOLLOW:
        for label in "ABC":
            key = (block,"offen",label)
            if (*key,"reaktion") not in records:
                continue
            lines.append(f"## {block} · offen · {label}")
            lines.append(plans[block]["stamp"]["spec"]["cases"]["offen"])
            for phase in ("beratung","reaktion","anschluss"):
                if (*key,phase) in records:
                    lines.extend(["### "+phase, records[key + (phase,)]["text"]])
            rows.append([block,label]+[""]*6)
    if lines:
        (base/"dialoge.md").write_text("\n\n".join(lines)+"\n")
    path = base/"dialoge.csv"
    if len(records)==30 and not path.exists():
        with path.open("x",newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Block","ID","Zielwahl","Eigener Grund","Bezug","Anschluss",
                             "Beleg Reaktion","Beleg Anschluss"])
            writer.writerows(rows)
    print(f"{len(records)}/30 neue Antworten gespeichert.",flush=True)


def run(args,base,plans,configs):
    records, sessions = {}, set()
    budget = args.limit
    try:
        for i,key in enumerate(schedule(plans),1):
            block,case,label,phase = key
            plan = plans[block]
            folder = base/block/f"{case}-{label}"
            folder.mkdir(exist_ok=True)
            if not (folder/(phase+".result.json")).exists():
                if not budget:
                    print(f"Weiter mit make benchmark-goal-series RESUME={base.name}")
                    break
                print(f"{i}/30 {block}",end=" ",flush=True)
                budget -= 1
            prompt = plan["stamp"]["spec"]["cases"][case]
            session = None
            if phase=="reaktion":
                history = [dict(user=prompt,assistant=records[block,case,label,"beratung"]["text"])]
                prompt = goal.triad.simulate(plan["stamp"]["simulation"],history)
            if phase=="anschluss":
                prompt = records[block,case,label,"reaktion"]["text"]
                session = records[block,case,label,"beratung"]["session"]
            with tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp)
                config = configs[plan["cases"][case][label]]
                if config and phase!="reaktion":
                    (work/"AGENTS.md").write_text(config)
                records[key] = invoke(args,folder,work,phase,prompt,sessions,session)
    finally:
        export(base,plans,records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live",action="store_true")
    parser.add_argument("--resume")
    parser.add_argument("--limit",type=int,choices=range(1,31),default=30)
    args = parser.parse_args()
    goal.triad.check_freeze()
    configs,stamp = configuration()
    if not args.live:
        print("Offline · 18 Erstberatungen + 6 freie Reaktionen + 6 Anschlussberatungen")
        return
    args.cli = shutil.which("codex") or core.BUNDLED
    args.model,args.effort = stamp["model"],stamp["effort"]
    if args.resume:
        if not re.fullmatch("zielserie-[a-z0-9_]+",args.resume):
            parser.error("Ungültige Laufkennung")
        base = OUT/args.resume
        plans = {b:read(base/b/"plan.json") for b in BLOCKS}
        expected = design(stamp)
        if any(plans[b]["stamp"]!=expected[b]["stamp"] for b in BLOCKS):
            parser.error("Konfiguration seit Start geändert")
    else:
        OUT.mkdir(exist_ok=True,parents=True)
        base = Path(tempfile.mkdtemp(prefix="zielserie-",dir=OUT))
        plans = design(stamp)
        for block,plan in plans.items():
            (base/block).mkdir()
            core.save(base/block/"plan.json",plan)
    print(base,flush=True)
    run(args,base,plans,configs)


if __name__=="__main__":
    try:
        main()
    except (ValueError,RuntimeError,OSError) as exc:
        raise SystemExit(str(exc))
