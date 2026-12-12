"""Plantilla proporcional con paso físico independiente del formato."""

from io import BytesIO
from math import cos, pi, sin

import pymupdf as fitz
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas


def crear(f, resource):
    W, H = f["mm"]
    z = min(W / 210, H / 297)
    step = f.get("paso", 5)
    if step < 1:
        raise ValueError("Paso demasiado pequeño")
    left = max(20 * z, f.get("margen", 0))
    nx = int((W - left - 20 * z + 0.00001) / step)
    ny = int((H - 102 * z + 0.00001) / step)
    if min(nx, ny) < 2:
        raise ValueError("Revisar márgenes y paso")
    X = (left + W - 20 * z) / 2
    L = X - nx * step / 2
    R = W - 20 * z - (L - left)
    T = 43 * z + (H - 102 * z - ny * step) / 2
    D = T + ny * step
    stream = BytesIO()
    c = Canvas(stream, pagesize=(W * mm, H * mm))
    c.scale(mm, mm)
    a, b, _d = [HexColor("#" + s.lstrip("#")) for s in f["paleta"]]

    def pic(key, x, y, w, h, alpha=1, label=None):
        c.saveState()
        c.setFillAlpha(alpha)
        if key in f["recursos"]:
            im = ImageReader(str(resource(key)))
            iw, ih = im.getSize()
            k = min(w / iw, h / ih)
            c.drawImage(
                im, x - iw * k / 2, H - y - ih * k / 2, iw * k, ih * k, mask="auto"
            )
        elif label:
            font = "Times-BoldItalic"
            size = min(h, w / c.stringWidth(label, font, 1))
            c.setFont(font, size)
            c.setFillColor(a, alpha=alpha)
            c.drawCentredString(x, H - y - size * 0.29, label)
        else:
            star(x, y, min(w, h) * 0.41, alpha)
        c.restoreState()

    def star(x, y, s, o=0.7):
        c.saveState()
        c.setStrokeColor(a, alpha=o)
        c.setFillColor(b, alpha=o * 0.6)
        c.setLineWidth(0.36 * z)
        p = c.beginPath()
        for i in range(8):
            t = i * pi / 4
            r = s * (0.32 if i % 2 else 1)
            (p.lineTo if i else p.moveTo)(x + r * cos(t), H - y + r * sin(t))
        p.close()
        c.drawPath(p, fill=1)
        c.restoreState()

    pic("logo", 41 * z, 22 * z, 72 * z, 34 * z, label=f["tema"])
    pic("marca", W * 0.475, 22 * z, 35 * z, 35 * z)
    if f["nombre"]:
        pic("nombre", W * 0.756, 22 * z, W * 0.394, 34 * z, label=f["nombre"])
    else:
        pic("icono", W * 0.756, 22 * z, 32 * z, 30 * z)
    star(W - 7 * z, 10 * z, 3 * z)
    for side, x in enumerate([L - 10 * z, R + 10 * z]):
        for j, v in enumerate([0.04, 0.125, 0.37, 0.47, 0.61, 0.84, 0.94]):
            y = T + (D - T) * (1 - v if side else v)
            key = [
                "destello",
                "icono",
                "destello",
                "detalle",
                "destello",
                "detalle",
                "destello",
            ][j]
            s = (14 if key == "icono" else 8) * z
            pic(key, x, y, s, s, 0.86)
        for v in [0.255, 0.745]:
            y = T + (D - T) * v
            for delta, col in [(0, a), (3, b)]:
                c.setStrokeColor(col, alpha=0.52)
                c.setLineWidth(1.9 * z)
                u = x + (delta - 1.5) * z
                q = (-1 if side else 1) * 4 * z
                c.bezier(
                    u - q,
                    H - y - 11 * z,
                    u - q,
                    H - y,
                    u + q,
                    H - y,
                    u + q,
                    H - y + 11 * z,
                )
    Y = (T + D) / 2
    alpha = f.get("opacidad", {}).get("8", 0.115)
    pic("marca", X, Y - 22 * z, 38 * z, 37 * z, alpha)
    if f["nombre"]:
        pic("nombre", X, Y + 19 * z, 112 * z, 43 * z, alpha, f["nombre"])
    else:
        pic("logo", X, Y + 19 * z, 112 * z, 43 * z, alpha, f["tema"])
    for sign in [-1, 1]:
        star(X + sign * 34 * z, Y - 22 * z, 5 * z, 0.2)
    c.setStrokeColor(b)
    c.setLineWidth(0.125)
    for j in range(1, nx):
        c.line(L + j * step, H - D, L + j * step, H - T)
    for j in range(1, ny):
        c.line(L, H - T - j * step, R, H - T - j * step)
    c.setStrokeColor(a, alpha=0.74)
    c.setLineWidth(0.43 * z)
    c.roundRect(L, H - D, R - L, D - T, min(3 * z, step * 0.8))
    c.roundRect(L - 5 * z, 20 * z, R - L + 10 * z, 34 * z, 3 * z)
    c.setFillColor(b, alpha=0.43)
    c.roundRect(L + 7 * z, 44 * z, 64 * z, 8 * z, 4 * z, stroke=0, fill=1)
    c.setFillColor(a)
    c.setFont("Times-BoldItalic", 6.4 * z)
    c.drawCentredString(L + 39 * z, 46 * z, "Notas importantes")
    for x in [L + 3 * z, L + 75 * z]:
        star(x, H - 48 * z, 3 * z)
    c.setLineWidth(0.24 * z)
    for i in [26, 32.5, 39]:
        c.line(L, i * z, R, i * z)
    pic("pie" if "pie" in f["recursos"] else "icono", X, H - 11 * z, 41 * z, 16 * z)
    for sign in [-1, 1]:
        star(X + sign * (R - L) / 2, H - 13 * z, 6 * z)
        c.setLineWidth(1.6 * z)
        c.setStrokeColor(b)
        c.bezier(
            X + sign * 22 * z,
            11 * z,
            X + sign * 40 * z,
            4 * z,
            X + sign * 59 * z,
            18 * z,
            X + sign * ((R - L) / 2 - 9 * z),
            11 * z,
        )
    c.save()
    return fitz.open(stream=stream.getvalue(), filetype="pdf")
