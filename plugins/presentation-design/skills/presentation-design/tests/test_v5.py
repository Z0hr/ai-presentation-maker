import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from design_studio import board, contrast, BORDERS, PALETTES, TYPE, GEOMETRY
from media_check import assess
from project_records import validate

class V5Tests(unittest.TestCase):
    def test_contrast(self):
        self.assertEqual(contrast("#ffffff", "#ffffff"), 1)
        self.assertLess(contrast("#eeeeee", "#ffffff"), 1.2)
        self.assertGreater(contrast("#000000", "#ffffff"), 20)

    def test_crop(self):
        r = assess((3840,2160),(960,540),(1920,1080))
        self.assertEqual(r["linear_upscale"], [2,2])
        self.assertFalse(r["native_detail_sufficient"])
        self.assertTrue(assess((3840,2160),(3840,2160),(1920,1080),2)["native_detail_sufficient"])

    def test_board(self):
        a=board("HIGH PERFORMANCE AND A LONG HEADLINE", PALETTES[0][1:])
        b=board("HIGH PERFORMANCE AND A LONG HEADLINE", PALETTES[1][1:])
        def data(s): return json.loads(re.search(r"const DATA=(.*);",s).group(1))
        x,y=data(a),data(b)
        self.assertNotEqual(x["catalog"]["palette"]["C00"],y["catalog"]["palette"]["C00"])
        self.assertEqual(len(x["catalog"]["border"]),17)
        self.assertEqual(len(x["catalog"]["type"]),12)
        self.assertGreaterEqual(len(x["catalog"]["geometry"]),16)
        self.assertIn("HIGH PERFORMANCE AND A LONG HEADLINE", x["title"])
        self.assertIn('\\u003c/script>', board("</script>",PALETTES[0][1:]))

    def test_records(self):
        records={"storyboard":{"schema_version":1,"slides":[{"id":"s1","asset_ids":["missing"]}]},
                 "verification":{"schema_version":1,"gates":[{"status":"passed","reason":"unknown"}]}}
        self.assertEqual(len(validate(records)),2)
        self.assertTrue(validate({"verification":{"schema_version":1,"gates":[{"status":"pending","reason":"player inaccessible"}]}},True))
        self.assertFalse(validate({"verification":{"schema_version":1,"gates":[{"status":"passed","reason":"observed","evidence":"frame.png","environment":"browser"}]}}))

    def test_js_syntax(self):
        for path in ("visual-studio.html","motion-studio.html","motion-studies.html"):
            s=(ROOT/"assets"/path).read_text()
            if path=="visual-studio.html":
                s=board("Test",PALETTES[0][1:])
            for script in re.findall(r"<script>(.*?)</script>",s,re.S):
                with tempfile.NamedTemporaryFile(suffix=".js",mode="w") as f:
                    f.write(script);f.flush()
                    subprocess.run(["node","--check",f.name],check=True)
if __name__ == "__main__":
    unittest.main()
