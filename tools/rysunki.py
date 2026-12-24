"""Rysuje docs/uklad.svg i docs/przekroj.svg z wymiarów w ramie.py."""
from pathlib import Path
import math
import ramie as m

DOCS = Path(__file__).resolve().parent.parent / "docs"
C = {"mk3": "#e07a1f", "druk": "#1b7a94", "kup": "#8a9096", "mk4": "#4a4f57", "ark": "#cfc9b4", "txt": "#22262b"}
FONT = 'font-family="DejaVu Sans, Arial, sans-serif"'


def t(x, y, s, size=15, kotwica="start", kolor=None, w="normal"):
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{kotwica}" '
            f'font-weight="{w}" fill="{kolor or C["txt"]}" {FONT}>{s}</text>')


def legenda(x, y, poz):
    o = []
    for k, s in poz:
        o.append(f'<rect x="{x}" y="{y - 12}" width="14" height="14" fill="{C[k]}"/>' + t(x + 20, y, s, 14))
        x += 40 + len(s) * 8.6
    return "".join(o)


def zapisz(nazwa, w, h, o):
    (DOCS / nazwa).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>' + "".join(o) + "</svg>\n", encoding="utf-8")


def panel(ox, oy, tytul, r, fi, z_ark, stol, na_lewym, na_prawym, stol_ark, sk=0.5):
    X = lambda x: ox + x * sk
    Y = lambda y: oy - y * sk

    def poly(p, fill, extra=""):
        pts = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in p.exterior.coords)
        return f'<polygon points="{pts}" fill="{fill}" {extra}/>'

    kr = 'stroke="#22262b" stroke-width="1"'
    prz = 'stroke="#8a9096" stroke-width="1.5" stroke-dasharray="5 4"'
    o = [t(X(-540), Y(505), tytul, 16, w="bold")]
    o.append(poly(m.box(-210, 0, 210, 460), "#e6e8ea", 'stroke="#4a4f57"'))
    dy = 0 if stol == 210 else m.SKOK_STOLU
    o.append(poly(m.box(-127, dy, 127, dy + 241), "#9aa0a8", kr))
    if stol_ark:
        o.append(poly(m.box(-127, 0, 127, 241), C["ark"], kr))
    o.append(poly(m.box(-210, 285, 210, 325), C["mk4"]))
    o.append(poly(m.box(120, 160, 200, 285), "#6b7078"))
    for poz, jest in ((m.BRUDNY, na_lewym), (m.CZYSTY, na_prawym)):
        o.append(poly(m.arkusz(*poz), C["ark"] if jest else "none", kr if jest else prz))
    if z_ark:
        o.append(poly(m.arkusz(r, fi), C["ark"], kr))
    if na_lewym == "w" or z_ark == "w" or stol_ark == "w":
        rr, ff = (m.BRUDNY if na_lewym == "w" else (r, fi))
        c = m.biegun(rr + m.CHWYTAK + 120, ff)
        o.append(f'<circle cx="{X(c[0]):.1f}" cy="{Y(c[1]):.1f}" r="16" fill="#69a84f" {kr}/>')
    o.append(poly(m.KOL, C["mk3"], kr))
    b, e, w = m.punkty(*m.ik(*m.biegun(r, fi)))
    kon = m.biegun(r + m.CHWYTAK, fi)
    for p, q, sz in ((w, kon, 60), (b, e, 50), (e, w, 50)):
        o.append(f'<line x1="{X(p[0]):.1f}" y1="{Y(p[1]):.1f}" x2="{X(q[0]):.1f}" y2="{Y(q[1]):.1f}" '
                 f'stroke="{C["druk"]}" stroke-width="{sz * sk}" stroke-linecap="{"butt" if sz == 60 else "round"}"/>')
    for p in (b, e, w):
        o.append(f'<circle cx="{X(p[0]):.1f}" cy="{Y(p[1]):.1f}" r="6" fill="#fff" {kr}/>')
    if tytul.startswith("1"):
        o += [t(X(0), Y(400), "MK4", 14, "middle"), t(X(0), Y(-690), "kolumna", 13, "middle"),
              t(X(-400), Y(-300), "stojak: wydruk", 13, "middle"), t(X(400), Y(-420), "czyste", 13, "middle")]
        for n, (px, py) in (("J1", b), ("J2", e), ("J3", w)):
            o.append(t(X(px) + 18, Y(py) + 5, n, 13, w="bold"))
    return "".join(o)


def uklad():
    r = m.R_CHWYT
    o = []
    kol = [330, 940]
    wier = [300, 1010]
    o.append(panel(kol[0], wier[0], "1. Chwyt i uniesienie przodu arkusza", r, 0, None, 210, None, "c", "w"))
    o.append(panel(kol[1], wier[0], "2. Stół odjeżdża do Y−4, ramię trzyma", r, 0, "w", -4, None, "c", None))
    o.append(panel(kol[0], wier[1], "3. Odłożenie arkusza z wydrukiem", *m.BRUDNY, None, -4, "w", "c", None))
    o.append(panel(kol[1], wier[1], "4. Czysty arkusz nad stołem, stół wraca", r, 0, "c", 210, "w", None, None))
    o.append(legenda(60, 1390, [("mk3", "kolumna Z, części z MK3"), ("druk", "człony drukowane"),
                                ("ark", "arkusz"), ("mk4", "MK4")]))
    o.append(t(60, 1420, "Rzut z góry w skali. Wymiary drukarki założone.", 14))
    zapisz("uklad.svg", 1260, 1440, o)


def przekroj():
    sk = 0.9
    X = lambda y: 60 + (y + 700) * sk
    Z = lambda z: 470 - z * sk
    kr = 'stroke="#22262b" stroke-width="1"'

    def rect(y0, z0, y1, z1, k, extra=kr):
        return f'<rect x="{X(y0):.0f}" y="{Z(z1):.0f}" width="{(y1 - y0) * sk:.0f}" height="{(z1 - z0) * sk:.0f}" fill="{C.get(k, k)}" {extra}/>'

    b = m.BAZA[1]
    o = [t(60, 34, "Przekrój boczny w chwili chwytania", 18, w="bold")]
    o.append(rect(-690, -18, 480, 0, "#d9c7a3"))
    o.append(rect(b - 190, 0, b - 65, 12, "druk"))
    for y in (b - 140, b - 100):
        o.append(rect(y - 4, 12, y + 4, 350, "mk3"))
    o.append(rect(b - 141, 12, b - 99, 52, "mk3"))
    o.append(rect(b - 125, 52, b - 115, 350, "mk3"))
    o.append(rect(b - 190, 345, b - 65, 360, "druk"))
    zc = 150
    o.append(rect(b - 165, zc - 55, b - 78, zc + 55, "druk"))
    o.append(rect(b - 78, zc - 55, b + 28, zc - 20, "druk"))
    o.append(rect(b - 25, zc - 20, b + 220, zc + 40, "druk"))
    o.append(rect(b + 170, zc + 42, b + 415, zc + 102, "#2b93ae"))
    o.append(rect(b - 78 + 5, zc - 97, b - 78 + 47, zc - 57, "mk3"))
    o.append(rect(b + 50, zc + 40, b + 92, zc + 80, "mk3"))
    o.append(rect(b + 225, zc + 102, b + 267, zc + 142, "mk3"))
    o.append(rect(b + 378, 92, b + 402, zc + 42, "druk"))
    o.append(rect(b + 370, 80, b + 432, 104, "#2b93ae"))
    o.append(rect(b + 432, 84, b + 472, 98, "druk"))
    o.append(rect(0, 88, 241, 91, "ark"))
    o.append(rect(0, 70, 241, 86, "#9aa0a8"))
    o.append(rect(-5, 0, 460, 45, "#e6e8ea"))
    o.append(rect(285, 45, 325, 400, "mk4"))
    o.append(rect(160, 170, 285, 250, "#6b7078"))
    o.append(rect(95, 91, 145, 135, "#69a84f"))
    for y, z, s, k in ((b - 205, 375, "4 pręty 8×320, 2 śruby Tr8 (MK3)", "start"),
                       (b + 5, zc + 50, "J1", "middle"), (b + 195, zc + 112, "J2", "middle"),
                       (b + 392, zc + 112, "J3", "middle"),
                       (b + 300, 60, "złącze narzędzia", "start"),
                       (120, 145, "wydruk", "middle"), (222, 262, "głowica", "middle"), (305, 410, "MK4", "middle")):
        o.append(t(X(y), Z(z), s, 14, k))
    yy = b - 215
    o.append(f'<line x1="{X(yy):.0f}" y1="{Z(107):.0f}" x2="{X(yy):.0f}" y2="{Z(287):.0f}" stroke="#22262b" stroke-width="2"/>')
    o.append(t(X(yy) + 6, Z(200), "Z", 14, w="bold"))
    for y0, y1, z, s in ((b, b + 195, -45, "195"), (b + 195, b + 390, -45, "195"), (b + 390, 0, -45, "80")):
        o.append(f'<line x1="{X(y0):.0f}" y1="{Z(z):.0f}" x2="{X(y1):.0f}" y2="{Z(z):.0f}" stroke="#22262b"/>')
        for q in (y0, y1):
            o.append(f'<line x1="{X(q):.0f}" y1="{Z(z) - 5:.0f}" x2="{X(q):.0f}" y2="{Z(z) + 5:.0f}" stroke="#22262b"/>')
        o.append(t((X(y0) + X(y1)) / 2, Z(z) + 20, s, 13, "middle"))
    o.append(legenda(60, 570, [("mk3", "z MK3"), ("druk", "do wydruku"), ("mk4", "MK4")]))
    zapisz("przekroj.svg", 1140, 600, o)


uklad()
przekroj()
