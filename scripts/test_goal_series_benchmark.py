import csv
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run_goal_series as s


class Series(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.configs = {"baseline":"", "1.4":"alt","1.5":"neu"}
        self.plans = s.design(dict(spec={"cases":s.goal.prompts()},
                                   transfer={"offen":"offen","fest":"fest"},
                                   simulation={"role":"R","instruction":"I"}))
        for b in s.BLOCKS:
            (self.base/b).mkdir()

    def test_schedule(self):
        tasks = list(s.schedule(self.plans))
        self.assertEqual(len(set(tasks)),30)
        self.assertTrue(all(k[-1]=="beratung" for k in tasks[:18]))
        self.assertEqual({(b,c) for b,c,l,p in tasks[18:]},{("L2","offen"),("M1","offen")})
        self.assertEqual(self.plans["L2"]["stamp"]["spec"],self.plans["L3"]["stamp"]["spec"])

    def test_roles_and_resume(self):
        calls = []
        def fake(args,work,prefix,prompt,session):
            block = prefix.parent.parent.name
            case,label = prefix.parent.name.split("-")
            key = block+case+label
            config = self.configs[self.plans[block]["cases"][case][label]]
            doc = work/"AGENTS.md"
            if prefix.name=="reaktion":
                self.assertFalse(doc.exists())
                self.assertIn("beratung"+key,prompt)
            else:
                self.assertEqual(doc.read_text() if doc.exists() else "",config)
            if prefix.name=="anschluss":
                self.assertEqual(session,"beratung"+key)
                self.assertEqual(prompt,"reaktion"+key)
            else:
                self.assertIsNone(session)
            calls.append(prefix)
            return session or prefix.name+key,[prefix.name+key]

        with patch.object(s.core,"call",side_effect=fake):
            for limit,count in [(18,18),(7,25),(30,30),(30,30)]:
                s.run(SimpleNamespace(limit=limit),self.base,self.plans,self.configs)
                self.assertEqual(len(calls),count)
        with (self.base/"dialoge.csv").open() as f:
            self.assertEqual(len(list(csv.reader(f))),7)
        self.assertEqual((self.base/"dialoge.md").read_text().count("### anschluss"),6)

    def test_failed_attempt_not_repeated(self):
        with patch.object(s.core,"call",side_effect=RuntimeError("stop")) as m:
            for exc in (RuntimeError, ValueError):
                with self.assertRaises(exc):
                    s.run(SimpleNamespace(limit=30),self.base,self.plans,self.configs)
            self.assertEqual(m.call_count,1)
