"""Validate an agenda order and plan pieces with exact calendar data; no image rendering."""
import argparse
import calendar
import copy
import json
from datetime import date
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
MONTHS = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio",
          "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
DAYS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

def calendar_data(year, week_starts_on="monday"):
    if not 1900 <= year <= 9998:
        raise ValueError("Calendar year outside supported range")
    if week_starts_on not in {"monday", "sunday"}:
        raise ValueError("Unknown week start")
    first = 0 if week_starts_on == "monday" else 6
    cal = calendar.Calendar(firstweekday=first)
    months = []
    for month in range(1, 13):
        weeks = [[date.isoformat() if date.month == month else None for date in week]
                 for week in cal.monthdatescalendar(year, month)]
        months.append({"month": month, "name": MONTHS[month - 1],
                       "days_in_month": calendar.monthrange(year, month)[1], "weeks": weeks})
    return {"year": year, "leap_year": calendar.isleap(year),
            "week_starts_on": week_starts_on, "day_labels": DAYS[first:] + DAYS[:first],
            "months": months, "holidays": []}

def grid_cells(dimensions, step, margin):
    """Mirror cuadricula.py geometry without requiring rendering dependencies."""
    width, height = dimensions["width_mm"], dimensions["height_mm"]
    scale = min(width / 210, height / 297)
    left = max(20 * scale, margin or 0)
    cells = [int((width - left - 20 * scale + .00001) / step),
             int((height - 102 * scale + .00001) / step)]
    if min(cells) < 2:
        raise ValueError("Grid does not fit the page, margin and step")
    return cells


def build_plan(order, root=ROOT):
    root = Path(root)
    schema = json.loads((root / "tribe/schemas/agenda-order.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    errors = [f"{'/'.join(map(str, e.absolute_path))}: {e.message}"
              for e in Draft202012Validator(schema).iter_errors(order)]
    if errors:
        raise ValueError("\n".join(errors))
    years = order.get("calendar_years")
    if years is None:
        day = date.fromisoformat(order["order_id"][6:16])
        first = day.year + int(day.month == 12)
        years = [first, first + 1]
    if years[1] != years[0] + 1:
        raise ValueError("Calendar years must be consecutive and ascending")
    specs = json.loads((root / "tribe/knowledge/agenda-specs.json").read_text(encoding="utf-8"))
    plan = specs["components"]
    optional = specs["optional_components"]
    if "side_label_height_mm" in order:
        side = optional["side_label"]
        side["profile"] = f"side_label_{order['side_label_height_mm']}"
        plan.append(side)
    if order.get("include_activities"):
        plan.append(optional["important_activities"])
    page = order["page"]
    interiors = order["interiors"]
    for piece in plan:
        if piece["profile"] == "a4_portrait":
            piece["profile"] = page["size"].lower() + "_portrait"
            dimensions = {key: page[key] for key in ("width_mm", "height_mm")}
        else:
            dimensions = copy.deepcopy(specs["profiles"][piece["profile"]])
        piece["dimensions_mm"] = dimensions
        if piece["id"] in {"calendar_current", "calendar_next"}:
            year = years[0 if piece["id"] == "calendar_current" else 1]
            piece["id"] = f"calendar_{year}"
            piece["label"] = f"Calendario {year}"
            piece["calendar_year"] = year
        piece["render_status"] = "NOT_GENERATED"
        piece["background"] = "white" if piece["low_ink"] else "theme_as_requested"
        if piece["low_ink"]:
            piece["themed_header_footer"] = order["interiors"]["themed_header_footer"]
            piece["full_color_background"] = False
        if piece["id"] == "grid_page":
            piece["watermark_opacity"] = interiors.get("watermark_opacity", piece["watermark_opacity"])
            piece["grid_mm"] = interiors.get("grid_mm", piece["grid_mm"])
            piece["grid_cells"] = grid_cells(dimensions, piece["grid_mm"], order["print"]["binding_margin_mm"])
        if "watermark_opacity" in piece:
            piece["watermark_opacity"] = interiors.get("watermark_opacities", {}).get(
                str(piece["number"]), piece["watermark_opacity"])
        if piece.get("ruling") == "lined":
            piece["line_spacing_mm"] = interiors["line_spacing_mm"]
        ppi = order["print"]["resolution_ppi"]
        piece["target_pixels"] = (
            {"width": round(dimensions["width_mm"] / 25.4 * ppi),
             "height": round(dimensions["height_mm"] / 25.4 * ppi)} if ppi else None)
        piece["suggested_files"] = [f"{piece['id']}.{ext}" for ext in order["print"]["requested_formats"]]
    return {
        "order_id": order["order_id"], "workflow": "agenda-design",
        "status": "PLAN_ONLY", "production_ready": False,
        "theme": copy.deepcopy(order["theme"]),
        "personalization": copy.deepcopy(order["personalization"]),
        "calendar_years": years, "artifacts": plan,
        "calendars": [calendar_data(year, order["week_starts_on"]) for year in years],
        "warnings": ["No images, PDFs or print files generated.",
                     "Binding margins, bleed and final visual/print QA require actual artifacts and job specifications."]
    }

def production_card(order, plan):
    """Map resolved order values to the rendering scripts without client assets."""
    pieces = {p["number"]: p for p in plan["artifacts"] if "number" in p}
    card = {
        "nombre": plan["personalization"]["name"] or "",
        "tema": plan["theme"]["description"],
        "anios": plan["calendar_years"],
        "inicio": 0 if order["week_starts_on"] == "monday" else 6,
        "mm": [order["page"][axis] for axis in ("width_mm", "height_mm")],
        "paso": pieces[8]["grid_mm"],
        "interlineado_mm": pieces[9]["line_spacing_mm"],
        "campos": pieces[5]["fields"],
        "opacidad": {str(i): pieces[i]["watermark_opacity"] for i in range(5, 10)},
        "paleta": ["7945A2", "DCCEEB", "373143"],
        "recursos": {}, "versiones": {},
    }
    if order["print"]["binding_margin_mm"] is not None:
        card["margen"] = order["print"]["binding_margin_mm"]
    return card


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", type=Path)
    parser.add_argument("--out", type=Path, help="Write JSON plan; never artwork")
    parser.add_argument("--ficha", type=Path, help="Create a new ficha.json; never overwrite a project")
    args = parser.parse_args()
    try:
        order = json.loads(args.order.read_text(encoding="utf-8"))
        plan = build_plan(order)
        if args.out and args.out.resolve() == args.order.resolve():
            raise ValueError("Keep the order separate from the plan")
        if args.ficha:
            if args.out and args.out.resolve() == args.ficha.resolve():
                raise ValueError("Keep the production card separate from the plan")
            args.ficha.parent.mkdir(parents=True, exist_ok=True)
            with args.ficha.open("x", encoding="utf-8") as output:
                json.dump(production_card(order, plan), output, ensure_ascii=False, indent=2)
    except (OSError, ValueError, KeyError) as exc:
        print(f"INVALID: {exc}")
        return 1
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"PLAN_ONLY: {len(plan['artifacts'])} pieces, calendar years {plan['calendar_years']}; no artwork generated.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
