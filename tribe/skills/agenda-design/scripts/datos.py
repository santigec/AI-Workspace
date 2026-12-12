"""Ficha de datos personalizada. Medidas de diseño en mm A4."""

from io import BytesIO

import pymupdf as fitz
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas

CAMPOS = [
    "Nombre completo",
    "Fecha de nacimiento",
    "Dirección",
    "Teléfono",
    "Correo electrónico",
    "Número de identificación",
    "Institución educativa",
    "Ocupación",
    "Contacto de emergencia",
    "Teléfono de emergencia",
    "Alergias / condiciones médicas",
    "Otras notas",
]


def crear(f, resource):
    W, H = f["mm"]
    z = min(W / 210, H / 297)
    out = BytesIO()
    c = Canvas(out, pagesize=(W * mm, H * mm))
    c.translate((W - 210 * z) * mm / 2, (H - 297 * z) * mm / 2)
    c.scale(mm * z, mm * z)
    a, b, d = [HexColor("#" + s.lstrip("#")) for s in f["paleta"]]

    def label(t, x, y, w, h, font="Times-BoldItalic", col=a, alpha=1):
        size = min(h, w / c.stringWidth(t, font, 1))
        c.setFillColor(col, alpha=alpha)
        c.setFont(font, size)
        c.drawCentredString(x, y - 0.29 * size, t)

    def art(k, x, y, w, h, alpha=1, t=""):
        if k in f["recursos"]:
            im = ImageReader(str(resource(k)))
            iw, ih = im.getSize()
            im.getRGBData()
            r = min(w / iw, h / ih)
            c.saveState()
            c.setFillAlpha(alpha)
            c.drawImage(
                im,
                x - iw * r / 2,
                y - ih * r / 2,
                iw * r,
                ih * r,
                mask="auto"
                if im.getTransparent() or getattr(im, "_dataA", None)
                else [247, 255, 247, 255, 247, 255],
            )
            c.restoreState()
        elif t:
            label(t, x, y, w, h, alpha=alpha)
        else:
            c.saveState()
            c.setStrokeColor(a, alpha=alpha)
            c.setLineWidth(0.36)
            for dx, dy in [(0, 1), (1, 0), (0.55, 0.55), (0.55, -0.55)]:
                c.line(
                    x - dx * w * 0.4,
                    y - dy * h * 0.4,
                    x + dx * w * 0.4,
                    y + dy * h * 0.4,
                )
            c.restoreState()

    def icon(k, x, y):
        key = f"campo{k + 1:02d}"
        if key in f["recursos"]:
            return art(key, x, y, 11, 11)
        c.saveState()
        c.translate(x, y)
        c.setStrokeColor(a)
        c.setFillColor(b)
        c.setLineWidth(0.55)

        def path(*pts):
            p = c.beginPath()
            p.moveTo(*pts[0])
            for pt in pts[1:]:
                p.lineTo(*pt)
            c.drawPath(p)

        if k == 0:
            c.circle(0, 2.4, 2, fill=1)
            c.roundRect(-4, -4, 8, 3.8, 1.8, fill=1)
        elif k == 2:
            c.circle(0, 1.6, 3, fill=1)
            c.circle(0, 1.6, 1)
            path((-2.4, 0), (0, -4), (2.4, 0))
        elif k in (3, 9):
            c.rotate(-35)
            c.roundRect(-2.6, -4.5, 5.2, 9, 1, fill=1)
            c.line(-0.6, -3.3, 0.6, -3.3)
            if k == 9:
                c.line(-1.5, 0.5, 1.5, 0.5)
                c.line(0, -1, 0, 2)
        elif k == 6:
            path((-5, 1), (0, 4), (5, 1), (0, -1), (-5, 1))
            path((-3, 0), (-3, -2), (0, -3), (3, -2), (3, 0))
            c.line(5, 1, 5, -3)
        elif k == 8:
            from math import cos, pi, sin

            path(
                *[
                    (r * sin(i * pi / 5), r * cos(i * pi / 5))
                    for i in range(11)
                    for r in [2 if i % 2 else 5]
                ]
            )
        elif k == 10:
            path(
                (-1.5, 4),
                (1.5, 4),
                (1.5, 1.5),
                (4, 1.5),
                (4, -1.5),
                (1.5, -1.5),
                (1.5, -4),
                (-1.5, -4),
                (-1.5, -1.5),
                (-4, -1.5),
                (-4, 1.5),
                (-1.5, 1.5),
                (-1.5, 4),
            )
        else:
            c.roundRect(-4.5, -3.4, 9, 6.8, 0.8, fill=1)
            if k == 1:
                c.line(-4.5, 1, 4.5, 1)
                for u in (-2, 2):
                    c.line(u, 2, u, 4.5)
            elif k == 4:
                path((-4, 3), (0, -0.5), (4, 3))
            elif k == 5:
                c.circle(-2, 0, 1.3)
                for v in (-1, 1):
                    c.line(0, v, 3, v)
            elif k == 7:
                path((-2, 3.4), (-2, 4.5), (2, 4.5), (2, 3.4))
                c.line(-4.5, 0, 4.5, 0)
            else:
                for v in (-1.7, 0, 1.7):
                    c.line(-3, v, 3, v)
        c.restoreState()

    for side in [-1, 1]:
        for y in (12, 252):
            c.setLineWidth(1.9)
            for j, col in enumerate((a, b)):
                c.setStrokeColor(col, alpha=0.54)
                h = y + 3 * j
                c.bezier(
                    105 + side * 8,
                    h,
                    105 + side * 52,
                    h + 12,
                    105 + side * 66,
                    h - 12,
                    105 + side * 102,
                    h + 3,
                )
        art("icono", 105 + side * 72, 254, 14, 12)
        art("icono", 105 + side * 78, 13, 21, 18)
        for y in (42, 92, 142, 192, 242):
            art("detalle", 105 + side * 99, y, 7, 8, 0.78)
            if y < 242:
                c.setFillColor(a, alpha=0.47)
                for j in range(10):
                    c.circle(105 + side * 99, y + 8 + j * 3.5, 0.32, fill=1, stroke=0)
    art("logo", 34, 275, 58, 31, t=f["tema"])
    if "titulo_datos" in f["recursos"]:
        art("titulo_datos", 94, 275, 60, 35)
    elif "titulo" in f:
        label(f["titulo"], 94, 275, 59, 12)
    else:
        label("Datos", 94, 283, 56, 15)
        label("Importantes", 94, 269, 59, 12)
    art("marca", 135, 282, 21, 21)
    if f["nombre"]:
        art("nombre", 174, 274, 56, 32, t=f["nombre"])
    else:
        art("icono", 174, 274, 32, 32)
    art("pie", 105, 12, 46, 21)
    alpha = f.get("opacidad", {}).get("5", 0.085)
    art("marca", 141, 179, 48, 48, alpha)
    art("logo", 141, 139, 78, 21, alpha, f["tema"])
    if f["nombre"]:
        art("nombre", 141, 109, 88, 33, alpha, f["nombre"])
    fields = f.get("campos", CAMPOS)
    if not fields:
        raise ValueError("Faltan campos")
    unit = 207 / (len(fields) + sum(t.lower() == "otras notas" for t in fields))
    top = 249
    for i, t in enumerate(fields):
        notes = t.lower() == "otras notas"
        bottom = top - unit * (2 if notes else 1)
        h = top - bottom - 1.3
        mid = (top + bottom) / 2
        c.setLineWidth(0.35)
        c.setStrokeColor(a, alpha=0.86)
        c.setFillColor(b, alpha=0.45)
        c.roundRect(12, bottom + 0.65, 71, h, 3, fill=1)
        c.roundRect(84.5, bottom + 0.65, 114, h, 3)
        icon(CAMPOS.index(t) if t in CAMPOS else 11, 21, mid)
        lines = ["Alergias / condiciones", "médicas"] if t == CAMPOS[10] else [t]
        for j, txt in enumerate(lines):
            label(
                txt,
                54.5,
                mid + ((len(lines) - 1) / 2 - j) * 5.2,
                52,
                4.9,
                "Helvetica-Bold",
                d,
            )
        c.saveState()
        c.setDash(1.4, 0.65)
        c.setLineWidth(0.28)
        for j in range(4 if notes else 1):
            y = bottom + 4.6 + j * h * 0.22
            c.line(89, y, 194, y)
        c.restoreState()
        top = bottom
    c.save()
    return fitz.open(stream=out.getvalue(), filetype="pdf")
