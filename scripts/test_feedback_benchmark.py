import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from types import SimpleNamespace

import run_feedback as f


class Pilot(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.tasks = f.design(f.read(f.HERE/"cases.json"), 1)
        self.args = SimpleNamespace(calibrate=False)
        self.calls = 0
        self.fail_control = False

    def fake(self, args, work, prefix, request):
        self.calls += 1
        t = next(t for t in self.tasks if t["name"]==prefix.parent.name)
        config = Path(work)/"AGENTS.md"
        if prefix.name.startswith("judge"):
            self.assertFalse(config.exists())
            self.assertNotIn("baseline", request)
            pair = json.loads(request.splitlines()[-1])
            grades = {}
            for label, answer in pair["antworten"].items():
                n = 0 if answer==t.get("low") and not self.fail_control else 2
                grades[label] = dict(P=n,E=n,T=n,X=n,U=1,Q=0,F=0,
                                     A=2 if t["kind"]=="produkt" else None,
                                     beleg=answer[:16],grund="Test")
            result = json.dumps(grades)
        else:
            self.assertEqual(config.exists(),prefix.name.startswith("iwip"))
            self.assertEqual(request,t["prompt"])
            self.assertNotIn(t["anchor"],request)
            result = "Ein Beispiel zum Testen."
        return str(self.calls),[result]

    def run_pilot(self):
        with patch.object(f.core,"call",side_effect=self.fake):
            return f.execute(self.args,self.base,self.tasks,"config","rubric")

    def test_paired_and_resume(self):
        self.assertEqual(self.run_pilot(),0)
        self.assertEqual(self.calls,29)
        self.assertEqual(len((self.base/"ratings.csv").read_text().splitlines()),19)
        self.assertNotIn("baseline",(self.base/"blind.md").read_text())
        self.assertIn("9/9",(self.base/"report.md").read_text())
        self.assertEqual(self.run_pilot(),0)
        self.assertEqual(self.calls,29)

    def test_calibration_stop(self):
        self.fail_control = True
        self.assertEqual(self.run_pilot(),1)
        self.assertEqual(self.calls,2)
        self.assertFalse((self.base/"ratings.csv").exists())

    def test_repetitions(self):
        tasks = f.design(f.read(f.HERE/"cases.json"),3)
        self.assertEqual(len(set(t["name"] for t in tasks)),29)

    def test_invalid_grade(self):
        item = dict(P=2,E=1,T=1,X=2,U=1,Q=0,F=0,A=None,beleg="erfunden",grund="Test")
        for key,val in (("beleg","erfunden"),("P",3),("Q",False),("A",1)):
            data = dict(item,beleg="Text")
            data[key]=val
            with self.assertRaises(ValueError):
                f.validate(json.dumps({"L":data,"R":data}),{"L":"Text","R":"Text"},False)

    def test_resume_legacy_only(self):
        old = dict(runner=f.PRE_RETRY_RUNNER, config="same")
        self.assertTrue(f.compatible(old,dict(old,runner="new")))
        self.assertFalse(f.compatible(old,dict(old,runner="new",config="different")))
        self.assertFalse(f.compatible(dict(old,runner="unknown"),dict(old,runner="new")))

    def test_tool_retries_and_resume(self):
        task = self.tasks[2]
        folder = self.base/task["name"]
        folder.mkdir()
        event = json.dumps(dict(type="item.started",item=dict(type="tool_call",tool="exec")))
        (folder/"iwip-1.jsonl").write_text(event)
        def simulate(args,work,prefix,request):
            if prefix.name=="iwip-2" and prefix.parent==folder:
                prefix.with_suffix(".jsonl").write_text(event)
                raise ValueError("Unzulässige Aktivität: tool_call")
            return self.fake(args,work,prefix,request)
        with patch.object(f.core,"call",side_effect=simulate):
            self.assertEqual(f.execute(self.args,self.base,self.tasks,"config","rubric"),0)
        self.assertEqual(f.read(folder/"iwip.json")["attempt"],3)
        self.assertIn("iwip-2.jsonl",(self.base/"report.md").read_text())

    def test_exhausted_pair_keeps_other_pairs(self):
        folder = self.base/self.tasks[2]["name"]
        folder.mkdir()
        for i in range(1,4):
            (folder/f"iwip-{i}.jsonl").write_text(json.dumps({"item":{"type":"tool_call"}}))
        self.assertEqual(self.run_pilot(),1)
        self.assertIn("8/9",(self.base/"report.md").read_text())
        self.assertFalse((folder/"iwip.json").exists())
