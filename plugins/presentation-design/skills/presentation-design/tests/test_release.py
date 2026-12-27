import pathlib
import sys
import unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"scripts"))
from project_records import validate

class Release(unittest.TestCase):
    def test_conflicting_choices(self):
        d = dict(schema_version=1, selected=dict(palette=["C01","C02"]), controls={}, colors={})
        self.assertTrue(any("conflicting palette" in e for e in validate({"design-system":d})))

    def test_missing_gate(self):
        records = {"brief":{"schema_version":1,"required_gates":["playback"]},
                   "verification":{"schema_version":1,"gates":[{"id":"playback","status":"not applicable","reason":"no player"}]}}
        self.assertTrue(any("unpassed gate playback" in e for e in validate(records,True)))
