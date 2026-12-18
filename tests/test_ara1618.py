import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from heat_transfer.core import DEMO, analyze, chart_svg
from heat_transfer.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestHeat(unittest.TestCase):
    def test_demo_conduction(self):
        self.assertAlmostEqual(analyze(DEMO)["conduction_w"], 1036.8, places=1)
    def test_demo_convection(self):
        self.assertAlmostEqual(analyze(DEMO)["convection_w"], 1836.0, places=1)
    def test_demo_radiation_and_total(self):
        s = analyze(DEMO)
        self.assertTrue(1000 < s["radiation_w"] < 1040, s["radiation_w"])
        self.assertAlmostEqual(s["total_w"],
            s["conduction_w"] + s["convection_w"] + s["radiation_w"], places=1)
    def test_dominant_and_shares(self):
        s = analyze(DEMO)
        self.assertEqual(s["dominant"], "convection")
        self.assertAlmostEqual(sum(r["value"] for r in s["rows"][:3]), 100, places=0)
    def test_no_convection_no_radiation(self):
        s = analyze(dict(DEMO, h_w_m2k=0, emissivity=0))
        self.assertEqual(s["dominant"], "conduction")
        self.assertEqual(s["total_w"], s["conduction_w"])
    def test_errors(self):
        for bad in [dict(DEMO, emissivity=2), dict(DEMO, thickness_m=0),
                    dict(DEMO, hot_k=200), dict(DEMO, area_m2=-1), {"area_m2": 1}]:
            with self.assertRaises(ValueError):
                analyze(bad)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("Convection", chart_svg())
    def test_trilingual_page(self):
        for needle in ['"en":', '"pt":', '"es":', "localStorage", "ara1618-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        for key in ["title", "subtitle", "hero", "headline", "m1", "r4", "limits"]:
            self.assertEqual(len(re.findall(r'"' + key + r'":', PAGE)), 3, key)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif"]:
                self.assertIn(link, txt, f)
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/parede.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh))["dominant"], "convection")

if __name__ == "__main__":
    unittest.main()
