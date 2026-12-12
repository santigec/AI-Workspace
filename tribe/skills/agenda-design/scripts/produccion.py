"""Ejecutar desde la carpeta del pedido con las dependencias de requirements.txt."""

import calendar
import datetime as dt
import hashlib
import json
import math
import re
import shutil
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

import pymupdf as fitz
from PIL import Image, ImageChops, ImageOps


def years(day):
    y = day.year + int(day.month == 12)
    return [y, y + 1]


def save():
    cfg.write_text(json.dumps(f, ensure_ascii=False, indent=2), encoding="utf8")


def register(key, path):
    if not re.fullmatch(r"[\w-]+", key):
        raise ValueError(key)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    target = Path("recursos") / (key + "-" + digest[:12] + path.suffix)
    target.parent.mkdir(exist_ok=True)
    if not target.exists():
        shutil.copyfile(path, target)
    if key == "nombre":
        f["nombre_arte"] = f["nombre"]
    f["recursos"][key] = {"ruta": str(target), "sha256": digest}
    save()


def resource(key):
    data = f["recursos"][key]
    path = Path(data["ruta"])
    if hashlib.sha256(path.read_bytes()).hexdigest() != data["sha256"]:
        raise ValueError("Revisar recurso " + key)
    return path


def check(path, w, h, white=False):
    expected = (round(w * 300 / 25.4), round(h * 300 / 25.4))
    with Image.open(path) as im:
        dpi = im.info.get("dpi", (0, 0))
        if im.size != expected or any(abs(v - 300) > 0.1 for v in dpi):
            raise ValueError((path, im.size, expected, dpi))
        if im.convert("RGBA").getchannel("A").getextrema()[0] < 255:
            raise ValueError("Transparencia en página final")
        red, green, blue = im.convert("RGB").split()
        ratio = ImageChops.darker(red, ImageChops.darker(green, blue)).histogram()[
            255
        ] / (im.width * im.height)
        print(path, expected, "blanco %.1f%%" % (100 * ratio))
        if white and ratio < f.get("blanco_min", 0.60):
            raise ValueError("Revisar cobertura y fondo blanco")


def export(doc, stem, w, h, white=False):
    stem = str(stem)
    doc.save(stem + ".pdf", deflate=True)
    with fitz.open(stem + ".pdf") as pdf:
        page = pdf[0]
        if max(abs(page.rect.width - w * mm), abs(page.rect.height - h * mm)) > 0.01:
            raise ValueError("Tamaño PDF")
        if re.search(r"\bagenda\b", page.get_text(), re.IGNORECASE):
            raise ValueError("Texto prohibido")
        pix = page.get_pixmap(dpi=300)
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        im.crop((0, 0, round(w * 300 / 25.4), round(h * 300 / 25.4))).save(
            stem + ".png", dpi=(300, 300)
        )
    check(stem + ".png", w, h, white)


def fit(src, stem, w, h):
    with Image.open(src) as raw:
        im = ImageOps.exif_transpose(raw)
        if abs(im.width / im.height * h / w - 1) > 0.003:
            raise ValueError("Recomponer al formato solicitado sin deformar")
        if min(im.width / w, im.height / h) * 25.4 < 299.5:
            print("AVISO: resolución original inferior a 300 ppp")
        doc = fitz.open()
        p = doc.new_page(width=w * mm, height=h * mm)
        p.insert_image(p.rect, stream=encoded(im))
        export(doc, stem, w, h)


def encoded(im):
    import io

    buf = io.BytesIO()
    im.convert("RGBA").save(buf, format="PNG")
    return buf.getvalue()


def color(s):
    return tuple(bytes.fromhex(s.lstrip("#"))[i] / 255 for i in range(3))


def interior(i):
    if i in (5, 8):
        if i == 5:
            from datos import crear

            return export(crear(f, resource), "05_Datos_" + slug, *f["mm"], True)
        from cuadricula import crear

        return export(crear(f, resource), "08_Cuadricula_" + slug, *f["mm"], True)
    W, H = f["mm"]
    doc = fitz.open()
    p = doc.new_page(width=W * mm, height=H * mm)
    accent, light, ink = map(color, f["paleta"])
    l, r = f.get("margen", 14), W - 10
    c = (l + r) / 2
    scale = min(W / 210, H / 297)

    def box(x, y, u, v):
        return fitz.Rect(x * mm, y * mm, u * mm, v * mm)

    def line(x, y, u, v):
        p.draw_line((x * mm, y * mm), (u * mm, v * mm), width=0.38, color=light)

    def text(x, y, t, size, col=accent, bold=True):
        font = "hebo" if bold else "helv"
        size *= scale
        width = fitz.get_text_length(t, fontname=font, fontsize=size)
        p.insert_text(
            (x * mm - width / 2, y * mm), t, fontsize=size, fontname=font, color=col
        )

    if "marca" in f["recursos"]:
        im = Image.open(resource("marca")).convert("RGBA")
        alpha = f.get("opacidad", {}).get(str(i), 0.045)
        im.putalpha(im.getchannel("A").point(lambda x: x * alpha))
        d = 0.22 * W
        p.insert_image(box(c - d, H / 2 - d, c + d, H / 2 + d), stream=encoded(im))
    if "icono" in f["recursos"]:
        p.insert_image(
            box(r - 16 * scale, 4, r, 4 + 16 * scale), filename=str(resource("icono"))
        )
    if i in (6, 7):
        year = f["anios"][i - 6]
        title = f"Calendario {year}"
        start = f.get("inicio", 0)
        months = [
            "Enero",
            "Febrero",
            "Marzo",
            "Abril",
            "Mayo",
            "Junio",
            "Julio",
            "Agosto",
            "Septiembre",
            "Octubre",
            "Noviembre",
            "Diciembre",
        ]
        seen = []
        for m, name in enumerate(months, 1):
            a, b = (r - l) / 3, (H - 33) / 4
            x = l + (m - 1) % 3 * a
            y = 24 + (m - 1) // 3 * b
            text(x + a / 2, y + b * 0.12, name, 13)
            line(x + 2, y + b * 0.17, x + a - 2, y + b * 0.17)
            for j in range(7):
                wd = (j + start) % 7
                text(
                    x + (j + 0.5) * a / 7,
                    y + b * 0.28,
                    "LMXJVSD"[wd],
                    9,
                    accent if wd >= 5 else ink,
                )
            for k, week in enumerate(
                calendar.Calendar(start).monthdayscalendar(year, m)
            ):
                for j, num in enumerate(week):
                    if num:
                        date = dt.date(year, m, num)
                        if date.weekday() != (start + j) % 7:
                            raise ValueError(date)
                        seen.append(date)
                        text(
                            x + (j + 0.5) * a / 7,
                            y + b * (0.39 + 0.105 * k),
                            str(num),
                            10,
                            accent if date.weekday() >= 5 else ink,
                            False,
                        )
        if [d.toordinal() for d in seen] != list(
            range(dt.date(year, 1, 1).toordinal(), dt.date(year + 1, 1, 1).toordinal())
        ):
            raise ValueError(year)
    else:
        title = "Notas importantes"
        spacing = f.get("interlineado_mm", 8)
        if (
            isinstance(spacing, bool)
            or not isinstance(spacing, (int, float))
            or not math.isfinite(spacing)
            or spacing < 1
        ):
            raise ValueError("El interlineado debe ser de al menos 1 mm")
        y = 28
        while y < H - 9:
            line(l, y, r, y)
            y += spacing
    text(c, 16, title, 23)
    component = str(year) if i in (6, 7) else "Notas"
    export(doc, f"{i:02d}_{component}_{slug}", W, H, True)


mm = 72 / 25.4
cfg = Path("ficha.json")
if __name__ == "__main__":
    usage = "Uso: produccion.py nuevo [Nombre] Tema | alta clave archivo | interiores [5 6 7 8 9] | ajustar origen base ancho alto | revisar archivo ancho alto [blanco]"
    if len(sys.argv) < 2:
        raise SystemExit(usage)
    cmd, *args = sys.argv[1:]
    valid_counts = {"nuevo": (1, 2), "alta": (2,), "ajustar": (4,), "revisar": (3, 4)}
    if cmd != "interiores" and len(args) not in valid_counts.get(cmd, ()):
        raise SystemExit(usage)
    if cmd == "revisar" and len(args) == 4 and args[3] != "blanco":
        raise SystemExit(usage)
    if cmd == "nuevo":
        if cfg.exists():
            raise FileExistsError(cfg)
        nombre, tema = args if len(args) == 2 else ("", args[0])
        if not tema.strip():
            raise SystemExit(usage)
        f = {
            "nombre": nombre,
            "tema": tema,
            "anios": years(dt.datetime.now(ZoneInfo("America/Guayaquil"))),
            "mm": [210, 297],
            "paso": 5,
            "interlineado_mm": 8,
            "paleta": ["7945A2", "DCCEEB", "373143"],
            "recursos": {},
            "versiones": {},
        }
        save()
    else:
        f = json.loads(cfg.read_text(encoding="utf8"))
        slug = re.sub(r"[^\w-]+", "_", f["nombre"] or "General")
        if cmd == "alta":
            register(args[0], Path(args[1]))
        elif cmd == "interiores":
            pieces = list(map(int, args or range(5, 10)))
            if any(index not in range(5, 10) for index in pieces):
                raise SystemExit(usage)
            for i in pieces:
                required = {"marca", "icono"}
                if i in (5, 8):
                    required.update(("logo", "detalle", "pie"))
                    if f["nombre"]:
                        required.add("nombre")
                        if f.get("nombre_arte") != f["nombre"]:
                            f["recursos"].pop("nombre", None)
                if i == 5:
                    required.add("titulo_datos")
                missing = sorted(required.difference(f["recursos"]))
                if missing:
                    print(f"BORRADOR {i:02d}: faltan recursos: {', '.join(missing)}")
                interior(i)
        elif cmd == "ajustar":
            fit(args[0], args[1], *map(float, args[2:]))
        elif cmd == "revisar":
            check(args[0], float(args[1]), float(args[2]), "blanco" in args)
        else:
            raise ValueError(cmd)
