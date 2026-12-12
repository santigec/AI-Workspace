"""Test agenda format and exact calendars; no visual generation implied."""
import importlib.util
import json
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_agenda_plan", ROOT / "scripts/build_agenda_plan.py")
agenda = importlib.util.module_from_spec(spec)
spec.loader.exec_module(agenda)

class AgendaPlanTests(unittest.TestCase):
    def setUp(self):
        self.order = json.loads((ROOT / "tribe/templates/orders/agenda-a4.example.json").read_text(encoding="utf-8"))

    def test_nine_a4_models_and_two_distinct_labels(self):
        plan = agenda.build_plan(self.order)
        pieces = plan["artifacts"]
        self.assertEqual(11, len(pieces))
        self.assertEqual(9, sum(p["dimensions_mm"] == {"width_mm": 210, "height_mm": 297} for p in pieces))
        dimensions = {p["id"]: p["dimensions_mm"] for p in pieces}
        self.assertEqual({"width_mm": 205, "height_mm": 165}, dimensions["agenda_label"])
        self.assertEqual({"width_mm": 205, "height_mm": 95}, dimensions["packaging_label"])
        self.assertTrue(all(p["render_status"] == "NOT_GENERATED" for p in pieces))
        self.assertFalse(plan["production_ready"])

    def test_actual_calendar_dates_align_with_weekday_columns(self):
        for year in (2026, 2027, 2028, 2100):
            for first in ("monday", "sunday"):
                data = agenda.calendar_data(year, first)
                seen = []
                for month in data["months"]:
                    for week in month["weeks"]:
                        self.assertEqual(7, len(week))
                        for column, value in enumerate(week):
                            if value is not None:
                                d = date.fromisoformat(value)
                                self.assertEqual(month["month"], d.month)
                                self.assertEqual((column + (0 if first == "monday" else 6)) % 7, d.weekday())
                                seen.append(value)
                expected_days = (date(year + 1, 1, 1) - date(year, 1, 1)).days
                self.assertEqual(expected_days, len(seen))
                self.assertEqual(expected_days, len(set(seen)))

    def test_leap_century_rule(self):
        self.assertEqual(29, agenda.calendar_data(2028)["months"][1]["days_in_month"])
        self.assertEqual(28, agenda.calendar_data(2100)["months"][1]["days_in_month"])

    def test_chosen_years_are_not_hardcoded(self):
        self.order["calendar_years"] = [2028, 2029]
        self.assertEqual([2028, 2029], [c["year"] for c in agenda.build_plan(self.order)["calendars"]])

    def test_interiors_are_white_with_thematic_watermark(self):
        pieces = agenda.build_plan(self.order)["artifacts"]
        for piece in pieces:
            if piece["low_ink"]:
                self.assertEqual("white", piece["background"])
                self.assertFalse(piece["full_color_background"])
        grid = next(p for p in pieces if p["id"] == "grid_page")
        self.assertTrue(grid["central_thematic_watermark"])
        self.assertTrue(grid["themed_header_footer"])

    def test_color_backgrounds_are_not_accepted_for_interiors(self):
        self.order["interiors"]["background"] = "pink"
        with self.assertRaises(ValueError):
            agenda.build_plan(self.order)

    def test_inside_cover_reverses_are_decorative_guards(self):
        pieces = agenda.build_plan(self.order)["artifacts"]
        for name in ("inside_front_cover", "inside_back_cover"):
            piece = next(p for p in pieces if p["id"] == name)
            self.assertEqual("theme_as_requested", piece["background"])
            self.assertFalse(piece["low_ink"])

    def test_default_inventory_and_opacities(self):
        self.order["interiors"].pop("watermark_opacity", None)
        self.order["interiors"].pop("watermark_opacities", None)
        pieces = agenda.build_plan(self.order)["artifacts"]
        self.assertEqual(list(range(1, 12)), [p["number"] for p in pieces])
        self.assertEqual(12, len(pieces[4]["fields"]))
        self.assertEqual(["grid_page", "important_notes"], [p["id"] for p in pieces[7:9]])
        self.assertEqual([.085, .045, .045, .115, .045],
                         [p["watermark_opacity"] for p in pieces[4:9]])
        self.assertEqual([34, 39], pieces[7]["grid_cells"])

    def test_per_piece_override_precedes_legacy_grid_opacity(self):
        self.order["interiors"].update(watermark_opacity=.06, watermark_opacities={"5": .09})
        pieces = agenda.build_plan(self.order)["artifacts"]
        self.assertEqual(.06, pieces[7]["watermark_opacity"])
        self.assertEqual(.09, pieces[4]["watermark_opacity"])
        self.order["interiors"]["watermark_opacities"]["8"] = .14
        self.assertEqual(.14, agenda.build_plan(self.order)["artifacts"][7]["watermark_opacity"])
        self.order["interiors"]["watermark_opacities"]["8"] = 14
        with self.assertRaises(ValueError):
            agenda.build_plan(self.order)

    def test_default_years_use_local_order_date_unless_explicit(self):
        self.order.pop("calendar_years", None)
        for day, expected in (("2026-11-30", [2026, 2027]), ("2026-12-01", [2027, 2028]),
                              ("2027-01-01", [2027, 2028])):
            self.order["order_id"] = f"order-{day}-001"
            self.assertEqual(expected, agenda.build_plan(self.order)["calendar_years"])
        self.order.update(order_id="order-2026-12-31-001", calendar_years=[2025, 2026])
        self.assertEqual([2025, 2026], agenda.build_plan(self.order)["calendar_years"])

    def test_variable_pages_do_not_resize_labels_or_grid_step(self):
        for size, width, height in (("A3", 297, 420), ("A5", 148, 210), ("custom", 184, 267)):
            self.order["page"].update(size=size, width_mm=width, height_mm=height)
            self.order["product_id"] = "agenda_" + size.lower()
            for side in (62, 65):
                self.order.update(side_label_height_mm=side, include_activities=True)
                pieces = agenda.build_plan(self.order)["artifacts"]
                self.assertEqual(13, len(pieces))
                self.assertEqual(5, pieces[7]["grid_mm"])
                self.assertEqual({"width_mm": width, "height_mm": height}, pieces[7]["dimensions_mm"])
                self.assertEqual("important_activities", pieces[-1]["id"])
                self.assertEqual(pieces[7]["dimensions_mm"], pieces[-1]["dimensions_mm"])
                self.assertEqual({"width_mm": 205, "height_mm": side}, pieces[11]["dimensions_mm"])
                self.assertEqual([165, 95], [p["dimensions_mm"]["height_mm"] for p in pieces[9:11]])

    def test_invalid_format_and_label_rejected(self):
        self.order["page"]["height_mm"] = 299
        with self.assertRaises(ValueError):
            agenda.build_plan(self.order)
        self.order["page"]["height_mm"] = 297
        self.order["side_label_height_mm"] = 64
        with self.assertRaises(ValueError):
            agenda.build_plan(self.order)

    def test_nonconsecutive_years_are_rejected(self):
        self.order["calendar_years"] = [2026, 2028]
        with self.assertRaises(ValueError):
            agenda.build_plan(self.order)

    def test_production_card_tracks_resolved_plan(self):
        self.order.pop("calendar_years")
        self.order.update(order_id="order-2026-12-12-001", week_starts_on="sunday")
        self.order["interiors"]["watermark_opacities"] = {"8": .13}
        self.order["print"]["binding_margin_mm"] = 22
        card = agenda.production_card(self.order, agenda.build_plan(self.order))
        self.assertEqual([2027, 2028], card["anios"])
        self.assertEqual(6, card["inicio"])
        self.assertEqual("", card["nombre"])
        self.assertEqual(22, card["margen"])
        self.assertEqual(.13, card["opacidad"]["8"])
        self.assertEqual(12, len(card["campos"]))
        self.assertEqual({}, card["recursos"])

    def test_absent_personalization_does_not_invent_name(self):
        self.assertIsNone(agenda.build_plan(self.order)["personalization"]["name"])

if __name__ == "__main__":
    unittest.main()
