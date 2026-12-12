"""Integration checks for the optional Agenda Design rendering environment."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "tribe/skills/agenda-design/scripts/produccion.py"
PLANNER = ROOT / "scripts/build_agenda_plan.py"
EXAMPLE = ROOT / "tribe/templates/orders/agenda-a4.example.json"


@unittest.skipUnless(all(importlib.util.find_spec(m) for m in ("pymupdf", "PIL", "reportlab")),
                     "Install Agenda Design rendering requirements")
class AgendaRenderingTests(unittest.TestCase):
    def test_plan_to_draft_and_preserve_existing_card(self):
        import pymupdf
        from PIL import Image

        with tempfile.TemporaryDirectory() as folder:
            work = Path(folder)
            order = json.loads(EXAMPLE.read_text(encoding="utf-8"))
            order.pop("calendar_years")
            order["order_id"] = "order-2026-12-12-001"
            order["personalization"]["name"] = "Ámbar"
            (work / "order.json").write_text(json.dumps(order), encoding="utf-8")
            plan = [sys.executable, PLANNER, "order.json", "--ficha", "ficha.json"]
            subprocess.run(plan, cwd=work, check=True, capture_output=True)
            card = work / "ficha.json"
            original = card.read_bytes()
            self.assertNotEqual(subprocess.run(plan, cwd=work, capture_output=True).returncode, 0)
            self.assertEqual(original, card.read_bytes())
            result = subprocess.run([sys.executable, ENGINE, "interiores"], cwd=work,
                                    check=True, capture_output=True)
            self.assertEqual(result.stdout.count(b"BORRADOR"), 5)
            for number, expected in enumerate(("Ámbar", "Calendario 2027", "Calendario 2028",
                                               "Ámbar", "Notas importantes"), start=5):
                pdf, = work.glob(f"{number:02d}_*.pdf")
                with pymupdf.open(pdf) as doc:
                    self.assertIn(expected, doc[0].get_text())
                    self.assertAlmostEqual(doc[0].rect.width * 25.4 / 72, 210, places=2)
                    self.assertAlmostEqual(doc[0].rect.height * 25.4 / 72, 297, places=2)
                with Image.open(pdf.with_suffix(".png")) as im:
                    self.assertEqual(im.size, (2480, 3508))
                    self.assertAlmostEqual(im.info["dpi"][0], 300, places=1)
