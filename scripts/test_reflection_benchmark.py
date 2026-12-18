import csv
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run_reflection as r


class Reflection(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.spec=r.read(r.SPEC)
        self.plan={"order":["baseline","iwip"]}
        self.calls=[]

    def fake(self,args,work,prefix,prompt,session):
        self.calls.append(prefix)
        side=prefix.parent.name
        if prefix.name.endswith("novice"):
            self.assertIsNone(session)
            self.assertFalse(list(Path(work).iterdir()))
            self.assertIn("Vorschlag "+side,prompt)
            self.assertNotIn("Vorschlag "+("iwip" if side=="baseline" else "baseline"),prompt)
            self.assertNotIn("Triff dazu",prompt)
            if int(prefix.name[:2])<11:
                self.assertNotIn("70 Minuten",prompt)
            return str(prefix), ["Eigene Idee"]
        self.assertEqual((Path(work)/"AGENTS.md").exists(),side=="iwip")
        self.assertNotIn(self.spec["role"],prompt)
        self.assertEqual(session,None if prefix.name.startswith("01") else side)
        return side, ["Vorschlag "+side]

    def pilot(self,n):
        with patch.object(r.core,"call",side_effect=self.fake):
            self.assertEqual(r.execute(SimpleNamespace(turns=n),self.base,self.plan,self.spec,"config"),0)

    def test_paired_budget_and_resume(self):
        self.pilot(4)
        self.assertEqual(len(self.calls),14)
        self.assertEqual(r.cost(4),14)
        self.assertEqual([x.parent.name for x in self.calls[:2]],self.plan["order"])
        self.pilot(20)
        self.assertEqual(r.cost(20),70)
        self.assertEqual(len(self.calls),70)
        self.pilot(20)
        self.assertEqual(len(self.calls),70)
        for side in self.plan["order"]:
            rows=r.read(self.base/side/"dialog.json")
            self.assertEqual([x["turn"] for x in rows if x["origin"]=="fest"],[1,5,11,17,20])

    def test_coding(self):
        self.pilot(4)
        file=next(self.base.glob("coding-*.csv"))
        with file.open() as f:
            rows=list(csv.reader(f))
        self.assertEqual(len(rows),21)
        rows[1][4:]=["Reflexionsimpuls","Vorschlag",""]
        rows[3][4:]=["Selbstreflexion","Eigene",""]
        rows[4][4:]=["Bezug","Vorschlag","Eigene"]
        with file.open("w") as f:
            csv.writer(f).writerows(rows)
        self.pilot(4)
        r.summarize(self.base,self.plan,file)
        self.assertIn("Reflexionsimpuls → Bezug → Selbstreflexion", file.with_suffix(".summary.md").read_text())
        rows[4][-1]="Erfunden"
        with file.open("w") as f:
            csv.writer(f).writerows(rows)
        with self.assertRaises(ValueError):
            r.summarize(self.base,self.plan,file)

    def test_no_retry(self):
        with patch.object(r.core,"call",side_effect=ValueError("tool_call")) as f:
            for _ in range(2):
                self.assertEqual(r.execute(SimpleNamespace(turns=4),self.base,self.plan,self.spec,"config"),1)
            self.assertEqual(f.call_count,1)
