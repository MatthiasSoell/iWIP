import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run_triad as t


class Triad(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.configs = {"baseline":"", "1.4":"alt", "1.5":"neu"}
        self.plan = t.design({"spec":t.read(t.SPEC)})
        self.args = SimpleNamespace(limit=3)
        self.calls = []

    def fake(self,args,work,prefix,prompt,session):
        config = work/"AGENTS.md"
        self.calls.append((prefix.name,config.read_text() if config.exists() else "",prompt,session))
        prefix.with_suffix(".jsonl").write_text(json.dumps({"usage":{"output_tokens":5}}))
        return session or str(len(self.calls)), ["Antwort " + str(len(self.calls))]

    def test_isolation_and_resume(self):
        with patch.object(t.core,"call",side_effect=self.fake):
            for i in range(1,9):
                t.run(self.args,self.base,self.plan,self.configs)
                self.assertEqual(len(self.calls),min(21,i*3))
        for start in [0,9,18]:
            self.assertEqual({c[1] for c in self.calls[start:start+3]},set(self.configs.values()))
            self.assertEqual(len({c[2] for c in self.calls[start:start+3]}),1)
            if start == 18:
                continue
            for i in range(start,start+3):
                first, sim, follow = self.calls[i::3][:3]
                self.assertEqual(sim[1],"")
                self.assertIsNone(sim[3])
                self.assertIn("Antwort "+str(i+1),sim[2])
                self.assertEqual(follow[1:],(first[1],"Antwort "+str(i+4),str(i+1)))
        self.assertNotIn("baseline",(self.base/"blind.md").read_text())

    def test_no_retry_after_error(self):
        with patch.object(t.core,"call",side_effect=RuntimeError("stop")) as m:
            with self.assertRaises(RuntimeError):
                t.run(self.args,self.base,self.plan,self.configs)
            with self.assertRaises(ValueError):
                t.run(self.args,self.base,self.plan,self.configs)
            self.assertEqual(m.call_count,1)

    def test_scoring(self):
        with patch.object(t.core,"call",side_effect=self.fake):
            t.run(self.args,self.base,self.plan,self.configs)
            t.run(self.args,self.base,self.plan,self.configs)
        path = self.base/"coding-06.csv"
        with self.assertRaises(ValueError):
            t.score(self.base,self.plan,path)
        with path.open("w",newline="") as f:
            writer = t.csv.writer(f)
            writer.writerow(["Header"])
            for i,label in enumerate("ABC"):
                writer.writerow(["folien",label,1,1,1,1,1,2,1,0,
                                 "Antwort "+str(i+1),"Antwort "+str(i+4)])
        t.score(self.base,self.plan,path)
        self.assertIn("baseline",path.with_suffix(".summary.md").read_text())
