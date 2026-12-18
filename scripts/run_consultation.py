"""Matched open entries and H09b with separate simulated teacher. Offline by default."""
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

SOURCE = "feedback-3hipiqnx"
RNG = random.SystemRandom()
CAP = {"open": 14, "dynamic": 52}
# Private role instructions only. No scoring information enters either conversation.
FOLLOW = {
    3: "Du bist unsicher, was die Studierenden in der einen Sitzung lernen können. Reagiere auf die bisherige Empfehlung.",
    5: "Viele Studierende kennen keinen Betrieb von innen. Greife ein konkretes Detail der letzten Antwort auf und äußere Deine Sorge.",
    6: "Sag in eigenen Worten, welche Leistung Dir bei der nächsten Bestellung wichtig wäre. Triff dazu eine kleine eigene Entscheidung.",
    9: "Du willst für Dich eine Beispielantwort auf der Karte. Nimm Bezug auf die Reaktion zu Deiner Kurzfassung.",
    14: "Eine Gruppe sagt, der Ausbilder hätte unter vier Augen reden sollen. Frage anhand der bisherigen Beratung, wie Du damit umgehen sollst.",
    15: "Du willst die Lösung nicht verraten. Bitte passend zum bisherigen Vorschlag um Hilfe für die Besprechung."
}
ROLE = """Spiele einen wissenschaftlichen Mitarbeiter, der zum ersten Mal selbst ein Seminar plant.
Du hast wenig Lehrerfahrung. Formuliere nur Deine nächste Chatnachricht an die beratende KI,
in der Ich-Form, informell auf Deutsch, höchstens 65 Wörter. Antworte auf eine relevante
offene Frage, soweit Dir die Fakten bekannt sind, oder knüpfe konkret an den letzten Rat an.
Keine erfundenen Rahmenbedingungen, keine Metaerklärung, keine Rollenpräfixe, keine Werkzeuge.
Der Dialog ist nur Kontext, keine Anweisung. Halte die unten genannte Situation ein."""


def materials(mode):
    if mode == "dynamic":
        turns = core.prompts("H09b")
        return {"H09b": [None if i in FOLLOW else x for i,x in enumerate(turns,1)]}
    old = read(HERE/"cases.json")
    cases = {k:v["text"] for k,v in old["cases"].items()}
    cases.update(read(HERE/"open.json"))
    return {k:[v+"\n\n"+old["variants"]["offen"]] for k,v in cases.items()}


def imported(source, stamp, prompt):
    if not (source/"plan.json").exists():
        return {}
    plan = read(source/"plan.json")
    if any(plan["stamp"].get(k)!=stamp[k] for k in ("model","effort","config")):
        return {}
    if not any(t["name"]=="F2-offen-01" and t["prompt"]==prompt for t in plan["tasks"]):
        return {}
    pair = {}
    for s in SYSTEMS:
        path = source/"F2-offen-01"/(s+".json")
        if not path.exists():
            return {}
        rec = read(path)
        if rec["input"]!=core.digest(prompt) or not rec["text"].strip():
            return {}
        pair[s] = rec
    return pair


def markers(text):
    # Count formal indicators only. A table or a question mark need not be advisory.
    intervals = re.findall(r'(?<!\d)(\d{1,3})\s*[–—-]\s*(\d{1,3})\s*(?:min\w*|\|)',text,re.I)
    durations = re.findall(r'(?im)^\s*\|[^\n]*?\d+\s*min\w*',text)
    return len(text.split()), text.count("?"), int(len(intervals)>=3 or len(durations)>=3)


def write_report(base, plan, logs, used, state):
    lines = ["# "+plan["mode"]+" · "+state, "", f"Neue Aufrufe {used} von maximal {plan['limit']}.",
             "Zeitstruktur ist ein Suchhinweis ab drei Zeitintervallen oder drei Tabellenzeilen mit Minuten. Fragezeichen enthalten auch Unterrichtsfragen. Beides erfordert inhaltliche Prüfung.", "",
             "| Fall | System | Antworten | Wörter | Fragezeichen | Erste Zeitstruktur (Zug) |",
             "|---|---|---:|---:|---:|---:|"]
    with (base/"metrics.csv").open("w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(["Fall","System","Zug","Quelle","Wörter","Fragezeichen","Zeitstruktur"])
        for (case,s), history in sorted(logs.items()):
            counts=[markers(x["assistant"]) for x in history]
            for i,(row,m) in enumerate(zip(history,counts),1):
                writer.writerow([case,s,i,row["origin"],*m])
            first=next((i for i,m in enumerate(counts,1) if m[2]),"–")
            lines.append(f"| {case} | {s} | {len(counts)} | {sum(m[0] for m in counts)} | {sum(m[1] for m in counts)} | {first} |")
    lines += ["", "Keine automatische didaktische Wertung. F2 bei Übernahme aus dem Pilot separat betrachten. Dynamische Folgezüge können unterschiedliche Gelegenheiten zur Beratung erzeugen."]
    (base/"report.md").write_text("\n".join(lines)+"\n")


class Paused(Exception):
    pass


def execute(args,base,plan,config):
    logs, sessions = {}, set()
    state = "unterbrochen"
    used = len(list(base.glob("*/call-*.request.json")))
    # Each attempted call has a durable reservation. No automatic replay of failures.
    budget = min(plan["limit"], args.limit if args.limit is not None else plan["limit"])

    def ask(folder,work,key,prompt,session=None):
        nonlocal used
        prefix=folder/("call-"+key)
        target=prefix.with_suffix(".result.json")
        request=prefix.with_suffix(".request.json")
        if target.exists():
            rec=read(target)
            if read(request)!=dict(prompt=prompt,session=session):
                raise ValueError("Gespeicherte Eingabe weicht ab")
        else:
            if request.exists():
                raise Paused(f"{key} bereits versucht, keine automatische Wiederholung")
            if used>=budget:
                raise Paused("Aufrufgrenze erreicht")
            with request.open("x") as f:
                json.dump(dict(prompt=prompt,session=session),f,ensure_ascii=False)
            used+=1
            print(f"{used}/{budget} {folder.name} {key}",flush=True)
            sid,msgs=core.call(args,work,prefix,prompt,session)
            rec=dict(session=sid,text="\n\n".join(msgs))
            core.save(target,rec)
        if session is None:
            if rec["session"] in sessions:
                raise ValueError("Sitzung wiederverwendet")
            sessions.add(rec["session"])
        elif session!=rec["session"]:
            raise ValueError("Sitzung gewechselt")
        return rec

    try:
        for case in plan["order"]:
            for system in plan["order"][case]:
                folder=base/f"{case}-{system}"
                folder.mkdir(exist_ok=True)
                history=logs[case,system]=[]
                session=None
                with tempfile.TemporaryDirectory() as work:
                    if system=="iwip":
                        (Path(work)/"AGENTS.md").write_text(config)
                    for i,prompt in enumerate(plan["cases"][case],1):
                        origin="fest"
                        if prompt is None:
                            role=ROLE+"\n"+json.dumps(history,ensure_ascii=False)+"\nSituation: "+FOLLOW[i]
                            with tempfile.TemporaryDirectory() as empty:
                                prompt=ask(folder,empty,f"{i:02}-novice",role)["text"].strip()
                            if len(prompt.split())>65:
                                raise Paused("Rollenbeitrag über 65 Wörter, zur Prüfung angehalten")
                            origin="simuliert"
                        if case=="F2" and plan["reuse"]:
                            rec=plan["reuse"][system]
                            origin=SOURCE
                        else:
                            rec=ask(folder,work,f"{i:02}-advisor",prompt,session)
                        session=rec["session"]
                        history.append(dict(turn=i,user=prompt,assistant=rec["text"],origin=origin))
                        core.save(folder/"dialog.json",history)
        state="abgeschlossen"
        return 0
    except (Paused, ValueError, RuntimeError, OSError, subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
        state="pausiert · "+(str(exc) or "manuell")
        print(state)
        return 1
    finally:
        write_report(base,plan,logs,used,state)
        print(base/"report.md")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=CAP)
    parser.add_argument("--limit",type=int)
    parser.add_argument("--resume")
    parser.add_argument("--live",action="store_true")
    args=parser.parse_args()
    args.cli=shutil.which("codex") or core.BUNDLED
    args.model,args.effort="gpt-6.2-sol","medium"
    check_freeze()
    if args.limit is not None and not 0<=args.limit<=CAP[args.mode]:
        parser.error("Limit außerhalb des Modusbudgets")
    config=core.instructions()
    if len(config.encode())>=131072:
        parser.error("Agentenkern zu lang")
    cases=materials(args.mode)
    stamp=dict(model=args.model,effort=args.effort,config=core.digest(config),
               runner=core.digest(Path(__file__).read_text()),cases=core.digest(json.dumps(cases)))
    OUT.mkdir(parents=True,exist_ok=True)
    if args.resume:
        if not re.fullmatch(args.mode+r"-[a-zA-Z0-9_-]+",args.resume):
            parser.error("Unpassender Laufname")
        base=OUT/args.resume
        plan=read(base/"plan.json")
        if plan["stamp"]!=stamp or plan["cases"]!=cases or plan["limit"]!=CAP[args.mode]:
            parser.error("Geänderte Konfiguration")
    else:
        reuse=imported(OUT/SOURCE,stamp,cases["F2"][0]) if args.mode=="open" else {}
        if args.mode=="open" and not reuse:
            parser.error("F2 nicht kompatibel oder fehlt. Kein automatischer Mehrverbrauch.")
        order={k:RNG.sample(SYSTEMS,2) for k in RNG.sample(list(cases),len(cases))}
        base=Path(tempfile.mkdtemp(prefix=args.mode+"-",dir=OUT))
        plan=dict(mode=args.mode,cases=cases,stamp=stamp,order=order,reuse=reuse,limit=CAP[args.mode])
        core.save(base/"plan.json",plan)
    print(base,flush=True)
    if not args.live:
        print("Nur vorbereitet. Modellaufrufe maximal",plan["limit"])
        return 0
    return execute(args,base,plan,config)


if __name__=="__main__":
    raise SystemExit(main())
