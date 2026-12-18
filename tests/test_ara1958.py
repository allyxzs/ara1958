import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from gf_baking_lab.core import analyse, demo_input, run_json
from gf_baking_lab.grafico import grafico_svg
from gf_baking_lab.server import handle, health_json
from gf_baking_lab.web import PAGINA

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_summary(self):
        r = analyse(demo_input())
        self.assertEqual(r["total_g"], 500)
        self.assertEqual(r["starch_pct"], 32)
        self.assertEqual(r["whole_grain_pct"], 64)
        self.assertEqual(r["binder_pct"], 4)
        self.assertEqual(r["protein_pct"], 5.2)
        self.assertEqual(r["hydration_pct"], [78, 92])
        self.assertEqual(r["water_g"], [390, 460])

    def test_scaling(self):
        data = demo_input()
        data["target_grams"] = 1000
        r = analyse(data)
        self.assertEqual(r["scaled"][0]["grams"], 400)
        self.assertEqual(sum(s["grams"] for s in r["scaled"]), 1000)

    def test_notes_and_products(self):
        r = analyse({"product": "cake", "blend": [
            {"flour": "Rice flour", "grams": 100, "kind": "whole grain"}]})
        self.assertEqual(r["hydration_pct"], [55, 70])
        self.assertTrue(any("starch share is low" in n for n in r["notes"]))

    def test_validation(self):
        for src in ('{"blend":[]}', '{"product":"pizza","blend":[{"flour":"x","grams":1}]}',
                    '{"blend":[{"flour":"x","grams":0}]}', "not json"):
            with self.assertRaises(ValueError):
                run_json(src)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo", "blend.json"), encoding="utf-8") as f:
            self.assertIn('"starch_pct": 32', run_json(f.read()))

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("Brown rice flour", grafico_svg())


class WebTest(unittest.TestCase):
    def test_health(self):
        self.assertEqual(health_json(), '{"ok":true,"agente":"ara1958","porta":19580}')

    def test_demo_and_post(self):
        code, _, body = handle("GET", "/api/demo", "")
        self.assertEqual(code, 200)
        self.assertIn("starch_pct", body)
        with open(os.path.join(ROOT, "exemplo", "blend.json"), encoding="utf-8") as f:
            code, _, _ = handle("POST", "/api/blend", f.read())
        self.assertEqual(code, 200)
        code, _, _ = handle("POST", "/api/blend", "{}")
        self.assertEqual(code, 400)
        code, _, _ = handle("GET", "/nope", "")
        self.assertEqual(code, 404)

    def test_page_trilingual(self):
        for needle in ("Gluten-Free Baking Lab", "Laboratório de Panificação Sem Glúten",
                       "Laboratorio de Panadería Sin Gluten",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "localStorage", "ara1958-lang", "documentElement.lang",
                       "cannot certify a recipe as safe",
                       "não certifica receita como segura",
                       "no certifica una receta como segura"):
            self.assertIn(needle, PAGINA)
        for key in ("title", "slogan", "inputLabel", "run", "resultLabel",
                    "disclaimer", "footer", "stat1", "stat4"):
            self.assertEqual(PAGINA.count(f'"{key}":'), 3, key)

    def test_readmes_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                s = f.read()
            self.assertIn("README.pt-BR.md", s)
            self.assertIn("README.es.md", s)
            self.assertIn("assets/demo.gif", s)


if __name__ == "__main__":
    unittest.main()
