import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run_consultation as c


class Consultation(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.args=SimpleNamespace(limit=None)
        self.calls=[]
        self.plan=dict(mode="dynamic",cases=c.materials("dynamic"),order={"H09b":list(c.SYSTEMS)},
                       limit=52,reuse={})

    def fake(self,args,work,prefix,prompt,session):
        self.calls.append(prefix)
        if prefix.name.endswith("novice"):
            self.assertFalse(list(Path(work).iterdir()))
            self.assertIsNone(session)
            self.assertIn("Vorschlag",prompt)
            return str(prefix), ["Ich möchte das selbst versuchen."]
        self.assertEqual((Path(work)/"AGENTS.md").exists(),prefix.parent.name.endswith("iwip"))
        self.assertNotIn(c.ROLE,prompt)
        if "03-advisor" in prefix.name:
            self.assertEqual(prompt,"Ich möchte das selbst versuchen.")
        return session or str(prefix), ["Vorschlag zum Unterricht."]

    def pilot(self):
        with patch.object(c.core,"call",side_effect=self.fake):
            return c.execute(self.args,self.root,self.plan,"config")

    def test_limit_and_resume(self):
        self.args.limit=4
        self.assertEqual(self.pilot(),1)
        self.assertEqual(len(self.calls),4)
        self.args.limit=None
        self.assertEqual(self.pilot(),0)
        self.assertEqual(len(self.calls),52)
        self.assertEqual(self.pilot(),0)
        self.assertEqual(len(self.calls),52)
        for s in c.SYSTEMS:
            history=c.read(self.root/f"H09b-{s}/dialog.json")
            self.assertEqual(len(history),20)
            self.assertEqual(sum(r["origin"]=="simuliert" for r in history),6)
            self.assertIn("70 Minuten",history[16]["user"])

    def test_open(self):
        cases=c.materials("open")
        self.plan.update(mode="open",cases=cases,order={k:list(c.SYSTEMS) for k in cases},
                         limit=14,reuse={s:dict(text="F2",session=s) for s in c.SYSTEMS})
        self.assertEqual(self.pilot(),0)
        self.assertEqual(len(self.calls),14)
        self.assertEqual(len(list(self.root.glob("*/dialog.json"))),16)

    def test_no_retry(self):
        with patch.object(c.core,"call",side_effect=ValueError("tool_call")) as call:
            self.assertEqual(c.execute(self.args,self.root,self.plan,"config"),1)
            self.assertEqual(c.execute(self.args,self.root,self.plan,"config"),1)
            self.assertEqual(call.call_count,1)

    def test_markers(self):
        self.assertEqual(c.markers("Wirklich?")[1:],(1,0))
        self.assertEqual(c.markers("0–5 Min. 5–10 Min. 10–20 Min.")[2],1)
        self.assertEqual(c.markers("| 5 Min. |\n| 15 Min. |\n| 10 Min. |")[2],1)

    def test_import_mismatch(self):
        c.core.save(self.root/"plan.json",dict(stamp=dict(model="wrong")))
        self.assertFalse(c.imported(self.root,dict(model="test"),"prompt"))
