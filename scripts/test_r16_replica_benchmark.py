import csv
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run_r16_replica as r


class Replica(unittest.TestCase):
    def test_matched_resumed_and_blind(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            configs={"baseline":"","1.5":"alt","1.6":"neu"}
            prompts={c:"Text"+c for c in r.CASES}
            plan=r.design({"cases":prompts})
            r.core.save(base/"plan.json",plan)
            seen=[]
            def fake(args,work,prefix,prompt,session):
                self.assertIsNone(session)
                doc=work/"AGENTS.md"
                seen.append((prompt,doc.read_text() if doc.exists() else ""))
                return str(len(seen)),["Beleg"]
            with patch.object(r.core,"call",side_effect=fake):
                for n in (6,12,12):
                    r.run(SimpleNamespace(limit=6),base,plan,configs)
                    self.assertEqual(len(seen),n)
            for batch in (seen[:6],seen[6:]):
                self.assertCountEqual(batch,[(p,s) for p in prompts.values() for s in configs.values()])
            self.assertNotIn("baseline",(base/"blind.md").read_text())
            path=base/"coding.csv"
            with self.assertRaises(ValueError):
                r.score(path)
            with path.open() as f:
                rows=list(csv.reader(f))
            for row in rows[1:]:
                row[2:]=[1,1,0,0,1,"Beleg"]
            with path.open("w",newline="") as f:
                csv.writer(f).writerows(rows)
            r.score(path)
            self.assertEqual(path.with_suffix(".summary.md").read_text().count("| 1 | 1 | 0 | 0 | 1 | 0 | 0 |"),12)
