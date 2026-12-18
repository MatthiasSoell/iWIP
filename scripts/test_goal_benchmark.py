import csv
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run_goal as g


class Goal(unittest.TestCase):
    def test_pair(self):
        p = g.prompts()
        self.assertEqual(p["fest"].replace(g.read(g.HERE/"goal.json")["priority"]+" ",""),p["offen"])

    def test_run_resume_and_score(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            configs = {"baseline":"", "1.4":"alt", "1.5":"neu"}
            plan = g.triad.design({"spec":{"cases":g.prompts()}})
            plan["order"] = [[c,l] for l in "ABC" for c in plan["cases"]]
            seen = []

            def fake(args,work,prefix,prompt,session):
                self.assertIsNone(session)
                doc = work/"AGENTS.md"
                seen.append((prompt,doc.read_text() if doc.exists() else ""))
                return str(len(seen)), ["Antwort"]

            with patch.object(g.core,"call",side_effect=fake):
                for expected in [3,6,6]:
                    g.run(SimpleNamespace(limit=3),base,plan,configs)
                    self.assertEqual(len(seen),expected)
            self.assertCountEqual(seen,[(p,c) for p in g.prompts().values() for c in configs.values()])
            self.assertNotIn("baseline",(base/"blind.md").read_text())
            g.core.save(base/"plan.json",plan)
            path = base/"coding-06.csv"
            with self.assertRaises(ValueError):
                g.score(path)
            with path.open() as f:
                rows = list(csv.reader(f))
            for r in rows[1:]:
                r[2:] = ["1","0","0",*(["0","-"] if r[0]=="offen" else ["-","0"]),"2","Antwort"]
            with path.open("w",newline="") as f:
                csv.writer(f).writerows(rows)
            g.score(path)
            self.assertEqual(path.with_suffix(".summary.md").read_text().count("baseline"),2)
