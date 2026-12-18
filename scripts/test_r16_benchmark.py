import csv
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run_r16 as r


class Pilot(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base=Path(tmp.name)
        self.configs={"baseline":"","1.5":"alt","1.6":"neu"}
        self.plan=r.design(dict(cases=r.read(r.HERE/"r16.json"),
                                role={"role":"Lehrperson","instruction":"kurz"}))
        r.core.save(self.base/"plan.json",self.plan)
        self.calls=[]

    def fake(self,args,work,prefix,prompt,session):
        case,label=prefix.parent.name.split("-")
        ph=prefix.name
        key=prefix.parent.name
        doc=work/"AGENTS.md"
        if ph=="reaktion":
            self.assertFalse(doc.exists())
            self.assertIn("beratung"+key,prompt)
        else:
            config=self.configs[self.plan["cases"][case][label]]
            self.assertEqual(doc.read_text() if doc.exists() else "",config)
            if ph=="beratung":
                self.assertEqual(prompt,self.plan["stamp"]["cases"][case])
        if ph=="anschluss":
            self.assertEqual(prompt,"reaktion"+key)
            self.assertEqual(session,"beratung"+key)
        else:
            self.assertIsNone(session)
        self.calls.append(prefix)
        return session or ph+key,[ph+key]

    def execute(self,limit=30,dialog=False):
        with patch.object(r.core,"call",side_effect=self.fake):
            r.run(SimpleNamespace(limit=limit,dialog=dialog),self.base,self.plan,self.configs)

    def test_schedule(self):
        for mapping in self.plan["cases"].values():
            self.assertCountEqual(mapping.values(),self.configs)
        for limit,dialog,n in [(6,False,6),(18,False,18),(3,True,21),(30,True,30),(30,True,30)]:
            self.execute(limit,dialog)
            self.assertEqual(len(self.calls),n)
        self.assertNotIn("baseline",(self.base/"blind.md").read_text())
        self.assertEqual((self.base/"dialoge.md").read_text().count("### anschluss"),6)

    def test_scoring(self):
        self.execute(dialog=True)
        for dialog,name in [(False,"coding"),(True,"dialoge")]:
            p=self.base/(name+".csv")
            with self.assertRaises(ValueError):
                r.validate(p,self.plan,dialog)
            with p.open() as f:
                rows=list(csv.reader(f))
            for row in rows[1:]:
                key="-".join(row[:2])
                row[2:]=(["1"]*4+["reaktion"+key,"anschluss"+key] if dialog
                         else ["1"]*6+["0","1","1","beratung"+key])
            with p.open("w",newline="") as f:
                csv.writer(f).writerows(rows)
        path=self.base/"coding.csv"
        with self.assertRaises(ValueError):
            r.score(path,None)
        self.assertFalse(path.with_suffix(".summary.md").exists())
        r.score(path,self.base/"dialoge.csv")
        self.assertEqual(path.with_suffix(".summary.md").read_text().count("2/2 | 1/1 | 0/3"),3)
        path.write_text(path.read_text().replace("beratungR1-A","falsch"))
        with self.assertRaises(ValueError):
            r.validate(path,self.plan,False)

    def test_no_retry(self):
        with patch.object(r.core,"call",side_effect=RuntimeError("stop")) as m:
            for exc in (RuntimeError,ValueError):
                with self.assertRaises(exc):
                    r.run(SimpleNamespace(limit=18,dialog=False),self.base,self.plan,self.configs)
            self.assertEqual(m.call_count,1)
