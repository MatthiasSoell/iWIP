"""Fresh matched H09b cases, at most three calls per invocation."""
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
from run_feedback import HERE, OUT, read
from run_reflection import simulate, invoke

REFS = {"baseline": None, "1.4": "9fffcca89e2c24a34c9a2746451ce6eb827a6493",
        "1.5": "7b016b52e3e53fc5a3e7db9e4631a7f706b89da4"}
SPEC = HERE / "triad.json"
FIELDS = ["Wahlfrage", "Begründungsimpuls", "Eigene Wahl", "Eigener Grund",
          "Bezug", "Fachqualität", "Auftrag", "Unnötige Frage"]


def configuration():
    configs = {k: core.instructions(ref) if ref else "" for k, ref in REFS.items()}
    stamp = dict(refs=REFS, hashes={k:core.digest(v) for k,v in configs.items()},
                 model="gpt-6.2-sol", effort="medium", spec=read(SPEC),
                 code=[core.digest(p.read_text()) for p in
                       (Path(__file__), Path(__file__).with_name("run_reflection.py"),
                        Path(core.__file__))])
    return configs, stamp


def design(stamp):
    rng = random.SystemRandom()
    cases = {}
    for case in stamp["spec"]["cases"]:
        cases[case] = dict(zip("ABC", rng.sample(list(REFS), 3)))
    return dict(stamp=stamp, cases=cases)


def schedule(plan):
    for case, mapping in plan["cases"].items():
        for phase in ("beratung", "reaktion", "anschluss"):
            if case == "auftrag" and phase != "beratung":
                continue
            for label, cond in mapping.items():
                yield case, label, cond, phase


def export(base, plan):
    lines, costs, rows = [], [], []
    for case, label, _, phase in schedule(plan):
        folder = base / (case + "-" + label)
        path = folder / (phase + ".result.json")
        if not path.exists():
            continue
        if phase == "beratung":
            lines.append(f"## {case} · {label}\n\n" + plan["stamp"]["spec"]["cases"][case])
            rows.append([case, label] + [""] * (len(FIELDS)+2))
        answer = read(path)["text"]
        lines.append(f"### {phase}\n\n{answer}")
        raw = folder / (phase + ".jsonl")
        usage = json.loads(raw.read_text().splitlines()[-1]).get("usage") or {}
        costs.append([case,label,phase,len(answer.split())] +
                     [usage.get(k,"") for k in ("input_tokens","cached_input_tokens","output_tokens")])
    (base/"blind.md").write_text("\n\n".join(lines)+"\n")
    for name, header, data in [
        ("usage.csv", ["Fall","ID","Phase","Wörter","Input","Cache","Output"], costs),
        ("coding-%02d.csv" % len(costs), ["Fall","ID",*FIELDS,"Beleg Beratung","Beleg Reaktion"], rows)]:
        path = base/name
        if name.startswith("coding") and path.exists():
            continue
        with path.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(data)
    msg = f"{len(costs)}/{len(list(schedule(plan)))} Antworten gespeichert."
    if len(list(base.glob("*/*.request.json"))) > len(costs):
        msg += " Unvollständiger Versuch. Fehlerprotokoll prüfen, keine automatische Wiederholung."
    elif len(costs) < len(list(schedule(plan))):
        msg += f" Weiter nach Kontingentprüfung mit make benchmark-triad RESUME={base.name}"
    (base/"report.md").write_text("# H09b · Dreiervergleich\n\n"+msg+"\n\n[Dialoge](blind.md) · [Verbrauch](usage.csv)\n")
    print(msg)


def run(args, base, plan, configs):
    spec = plan["stamp"]["spec"]
    sessions = set()
    budget = args.limit
    try:
        for case, label, cond, phase in schedule(plan):
            folder = base / (case + "-" + label)
            folder.mkdir(exist_ok=True)
            if not (folder/(phase+".result.json")).exists():
                if not budget:
                    break
                budget -= 1
            prompt, session = spec["cases"][case], None
            if phase == "reaktion":
                previous = read(folder/"beratung.result.json")
                prompt = simulate(spec,[dict(user=prompt,assistant=previous["text"])])
            if phase == "anschluss":
                prompt = read(folder/"reaktion.result.json")["text"]
                session = read(folder/"beratung.result.json")["session"]
            with tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp)
                if phase != "reaktion" and configs[cond]:
                    (work/"AGENTS.md").write_text(configs[cond])
                invoke(args,folder,work,phase,prompt,sessions,session)
    finally:
        export(base,plan)


def score(base, plan, path):
    # Unmask only after all available observations have been coded.
    rows = list(csv.reader(path.open(encoding="utf-8-sig", newline="")))[1:]
    expected = {(c,l) for c,l,_,phase in schedule(plan) if phase=="beratung"
                and (base/(c+"-"+l)/"beratung.result.json").exists()}
    if not expected or len(rows)!=len(expected) or {tuple(r[:2]) for r in rows}!=expected:
        raise ValueError("Für jeden vorliegenden Fall genau eine Zeile verwenden")
    result = ["# Dreiervergleich · Erstkodierung", "",
              "| Fall | System | " + " | ".join(FIELDS) + " |",
              "|---|---|"+"---|"*len(FIELDS)]
    for row in rows:
        case, label, *values = row
        folder = base/(case+"-"+label)
        sim = folder/"reaktion.result.json"
        if len(values)!=len(FIELDS)+2:
            raise ValueError("Spaltenzahl prüfen")
        for i, value in enumerate(values[:-2]):
            allowed = ("0","1","2") if i==5 else ("0","1")
            if i in (2,3,4) and not sim.exists():
                allowed = ("", "NA")
                values[i] = "–"
            if value not in allowed:
                raise ValueError(f"{folder.name}: {FIELDS[i]} prüfen")
        for source, quote in [(folder/"beratung.result.json",values[-2]),(sim,values[-1])]:
            if source.exists() and (not quote.strip() or quote not in read(source)["text"]):
                raise ValueError(f"{folder.name}: wörtlichen Beleg für {source.name} prüfen")
        result.append("| " + " | ".join([case,plan["cases"][case][label],*values[:-2]])+" |")
    output = path.with_suffix(".summary.md")
    output.write_text("\n".join(result)+"\n")
    print(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live",action="store_true")
    parser.add_argument("--resume")
    parser.add_argument("--limit",type=int,choices=(1,2,3),default=3)
    parser.add_argument("--coding",type=Path)
    args = parser.parse_args()
    if args.coding:
        if args.live or args.resume:
            parser.error("Kodierung nur offline")
        base = args.coding.parent
        return score(base,read(base/"plan.json"),args.coding)
    check_freeze()
    configs, stamp = configuration()
    args.model, args.effort = stamp["model"], stamp["effort"]
    args.cli = shutil.which("codex") or core.BUNDLED
    if args.resume:
        if not re.fullmatch(r"triad-[a-z0-9_]+",args.resume):
            parser.error("Ungültige Laufkennung")
        base = OUT/args.resume
        plan = read(base/"plan.json")
        if plan["stamp"] != stamp:
            parser.error("Konfiguration seit Start geändert")
    else:
        plan = design(stamp)
    if not args.live:
        print("Offline. 3 Bedingungen, 2 Dialogfälle und 1 Kontrollfall, 21 Aufrufe insgesamt.")
        return
    if not args.resume:
        OUT.mkdir(exist_ok=True,parents=True)
        base = Path(tempfile.mkdtemp(prefix="triad-",dir=OUT))
        core.save(base/"plan.json",plan)
    print(base,flush=True)
    run(args,base,plan,configs)


if __name__ == "__main__":
    try:
        main()
    except (ValueError,RuntimeError,OSError) as exc:
        raise SystemExit(str(exc))
