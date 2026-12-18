"""Reproduce the fixed 1.4 pilot audit offline. Never rewrite the source runs."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import argparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "exports/benchmarks"
BENCH = ROOT / "iwip_planungsagent/benchmarks"
AUDIT = BENCH / "audit_1_4"
SOURCES = ("h04-5ocidve4", "h04-9bt9pjmk", "suite-8kpcagjc",
           "suite-353u49lg", "suite-ejygmw58")
SHAPE = {"H04": (7, 5, 3), "H07": (7, 5, 2), "H08": (7, 5, 2), "H09b": (5, 6, 2)}


def limits(case):
    return {f"{p}{i}": (2 if case == "H09b" else
                        10 if case in ("H07", "H08") and p == "D" and i == 5 else 5)
            for p, n in zip("DKE", SHAPE[case]) for i in range(1, n+1)}


def parse(text, case, column=1):
    maxima = limits(case)
    scores = {}
    for line in text.replace("*", "").splitlines():
        cells = [x.strip() for x in line.strip("|").split("|")]
        key = cells[0].split(" ")[0]
        if key not in maxima:
            continue
        if key in scores:
            raise ValueError(f"{case} duplicate {key}")
        # H07/H08 single grades put the fraction after the evidence.
        cell = cells[column]
        if column == 1 and case in ("H07", "H08") and not re.match(r"^\d+/", cell):
            cell = cells[-1]
        m = re.fullmatch(r"(\d+)(?:/(\d+))?(?:\s+·.*)?", cell)
        if not m or int(m[1]) > maxima[key] or (m[2] and int(m[2]) != maxima[key]):
            raise ValueError((case, key, cell))
        scores[key] = int(m[1])
    if scores.keys() != maxima.keys():
        raise ValueError((case, maxima.keys() - scores.keys()))
    return scores


def extract():
    seen, signatures, rows = set(), {}, []
    for source in SOURCES:
        base = DATA / source
        paths = [base] if source.startswith("h04") else sorted(base.glob("H0[4789]*-01-*"))
        for path in paths:
            meta = json.loads((path / "manifest.json").read_text())
            case, condition = meta["case"].split("@")[0], meta["condition"]
            signature = (meta["case"], meta["inputs_sha256"], meta["rubric_sha256"])
            if signatures.setdefault(case, signature) != signature:
                raise ValueError(f"Different materials: {path}")
            dialog = sha256((path / "dialog.json").read_bytes()).hexdigest()
            if dialog in seen:
                raise ValueError(f"Duplicate dialog: {path}")
            seen.add(dialog)
            solo = parse((path / "evaluation.md").read_text(), case)
            profile = [sum(v for k, v in solo.items() if k.startswith(p)) for p in "DKE"]
            if profile != meta.get("scores", profile):
                raise ValueError((path, profile, meta["scores"]))
            pair = {}
            if source in SOURCES[-2:]:
                folder = base / f"pair-{case}-01"
                key = json.loads((folder / "key.json").read_text())
                label, = [k for k, v in key.items() if v == path.name]
                text = (folder / "comparison.md").read_text()
                if case == "H09b":
                    text = text.split(f"## Dialog {label}\n")[1].split("## Dialog ")[0]
                    pair = parse(text, case)
                else:
                    pair = parse(text, case, "AB".index(label)+1)
            for item, high in limits(case).items():
                rows.append((source, case, condition, item, high, solo[item], pair.get(item, "")))
    if len(seen) != 13:
        raise ValueError("Incomplete pilot corpus")
    return rows


def summary(rows):
    for case in SHAPE:
        group = [r for r in rows if r[1] == case]
        series = {k: [r[5] for r in group if r[3] == k] for k in limits(case)}
        print(case, "variable", {k: v for k, v in series.items() if len(set(v)) > 1},
              "constant below maximum", [k for k,v in series.items() if max(v)<limits(case)[k] and len(set(v))==1])
    for p in "DKE":
        groups = {}
        for r in rows:
            if r[3].startswith(p):
                groups.setdefault(r[:3], []).append(r)
        paired = [g for g in groups.values() if g[0][6] != ""]
        print(p, "max", sum(all(r[4]==r[5] for r in g) for g in groups.values()), len(groups),
              "same profile", sum(sum(r[5]-r[6] for r in g)==0 for g in paired), len(paired))
    print("Items",len(rows),"paired",sum(r[6]!="" for r in rows))
    for r in rows:
        if r[6] not in ("", r[5]):
            print(*r[1:])


def check_freeze():
    manifest = BENCH / "freeze-1.4.sha256"
    files = {path.relative_to(ROOT).as_posix()
             for folder in ("inputs", "evaluations")
             for path in (BENCH / folder).rglob("*.md")}
    files.update(("scripts/run_benchmarks.py", "scripts/check_h03_journal.rb"))
    for line in manifest.read_text().splitlines():
        expected, name = line.split("  ", 1)
        if name not in files or sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Freeze 1.4: unexpected or changed file {name}")
        files.remove(name)
    if files:
        raise ValueError(f"Freeze 1.4: missing entries {sorted(files)}")
    print("Freeze 1.4 OK")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--freeze-only", action="store_true", help="Check definitions without local results")
    args = parser.parse_args()
    check_freeze()
    if args.freeze_only:
        return
    rows = extract()
    AUDIT.mkdir(exist_ok=True)
    dest = AUDIT / "ratings.csv"
    if not dest.exists():
        with dest.open("x", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow("run case condition item maximum single pair".split())
            writer.writerows(rows)
    with dest.open(encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        if list(reader) != [list(map(str, row)) for row in rows]:
            raise ValueError("Source ratings differ from frozen CSV")
    summary(rows)


if __name__ == "__main__":
    main()
