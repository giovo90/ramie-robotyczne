"""Rysuje docs/uklad.svg (rzut z góry) i docs/przekroj.svg (przekrój boczny) z wymiarów w ramie.py."""
from pathlib import Path
import ramie as m

DOCS = Path(__file__).resolve().parent.parent / "docs"
C = {"mk3": "#e07a1f", "druk": "#1b7a94", "kup": "#8a9096", "mk4": "#4a4f57", "ark": "#cfc9b4",
     "blat": "#e3d3b0", "wydruk": "#69a84f", "txt": "#22262b"}
KR = 'stroke="#22262b" stroke-width="1"'


def t(x, y, s, size=15, kotwica="start", w="normal"):
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{kotwica}" font-weight="{w}" '
            f'fill="{C["txt"]}" font-family="DejaVu Sans, Arial, sans-serif">{s}</text>')


def legenda(x, y, poz):
    o = []
    for k, s in poz:
        o.append(f'<rect x="{x}" y="{y - 12}" width="14" height="14" fill="{C[k]}"/>' + t(x + 20, y, s, 14))
        x += 44 + len(s) * 8.6
    return "".join(o)


def wymiar(x0, y0, x1, y1, s, dx=0, dy=0, kotwica="middle"):
    o = f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#22262b"/>'
    pion = abs(x0 - x1) < 1
    for x, y in ((x0, y0), (x1, y1)):
        a, b = (5, 0) if pion else (0, 5)
        o += f'<line x1="{x - a:.0f}" y1="{y - b:.0f}" x2="{x + a:.0f}" y2="{y + b:.0f}" stroke="#22262b"/>'
    return o + t((x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy, s, 14, kotwica)


def zapisz(nazwa, w, h, o):
    (DOCS / nazwa).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'<rect width="{w}" height="{h}" fill="#fff"/>' + "".join(o) + "</svg>\n", encoding="utf-8")


def robot(poly, X, Y, bx, w, kat, z_ark, lok=1):
    from shapely.affinity import translate
    o = []
    if z_ark:
        a = translate(m.arkusz(*w, kat), bx, 0)
        o.append(poly(a, C["ark"], KR))
        c = a.centroid
        o.append(f'<circle cx="{X(c.x):.1f}" cy="{Y(c.y):.1f}" r="10" fill="{C["wydruk"]}" {KR}/>')
    o.append(poly(m.box(bx - 170, -45, bx + 60, 60), C["druk"], KR))
    o.append(poly(translate(m.KOLUMNA, bx, 0), C["kup"], KR))
    o.append(poly(m.box(bx - 70, -145, bx + 35, -75), C["druk"], KR))
    _, e = m.ik(*w, lok)
    import math
    k = (w[0] + m.CHWYTAK * math.cos(math.radians(kat)), w[1] + m.CHWYTAK * math.sin(math.radians(kat)))
    for p, q, sz in ((w, k, 60), (m.J1, e, 50), (e, w, 50)):
        o.append(f'<line x1="{X(p[0] + bx):.1f}" y1="{Y(p[1]):.1f}" x2="{X(q[0] + bx):.1f}" y2="{Y(q[1]):.1f}" '
                 f'stroke="{C["druk"]}" stroke-width="{sz * abs(X(1) - X(0)):.1f}" stroke-linecap="{"butt" if sz == 60 else "round"}"/>')
    for p in (m.J1, e, w):
        o.append(f'<circle cx="{X(p[0] + bx):.1f}" cy="{Y(p[1]):.1f}" r="4" fill="#fff" {KR}/>')
    return "".join(o)


def uklad():
    sk = 0.27
    o = [t(40, 34, "Rzut z góry: 4 drukarki, szyna 5 m", 18, w="bold")]
    for nr, (oy, tytul) in enumerate(((345, "1. Chwyt arkusza przy drukarce 2"),
                                     (755, "2. Arkusz wyciągnięty, przejazd wzdłuż szyny"),
                                     (1165, "3. Przejście przez poziom blatu z arkuszem"))):
        X = lambda x: 40 + x * sk
        Y = lambda y, oy=oy: oy - y * sk

        def poly(p, fill, extra="", X=X, Y=Y):
            return f'<polygon points="{" ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in p.exterior.coords)}" fill="{fill}" {extra}/>'
        o.append(t(X(0), Y(955), tytul, 16, w="bold"))
        o.append(poly(m.box(0, 0, 5000, 920), C["blat"], KR))
        o.append(poly(m.box(0, 22, 5000, 38), C["kup"]))
        srodki = [300 + 550 * i for i in range(4)]
        for i, sx in enumerate(srodki):
            o.append(poly(m.box(sx - 250, m.P, sx + 250, m.P + 550), "#eceef0", KR))
            if not (nr and i == 1):
                o.append(poly(m.box(sx - 127, m.P, sx + 127, m.P + 241), C["ark"], KR))
            else:
                o.append(poly(m.box(sx - 127, m.P, sx + 127, m.P + 241), "#9aa0a8", KR))
            o.append(poly(m.box(sx - 210, m.P + 285, sx + 210, m.P + 325), C["mk4"]))
            o.append(t(X(sx), Y(m.P + 440), f"MK4 nr {i + 1}", 13, "middle"))
        for i in range(4):
            x = 2900 + 290 * i
            o.append(poly(m.box(x - 127, 89, x + 127, 330), "none", 'stroke="#555" stroke-width="1.5" stroke-dasharray="5 4"'))
        o.append(t(X(3335), Y(380), "miejsca na wydruki", 13, "middle"))
        o.append(poly(m.box(4200 - 127, 89, 4200 + 127, 330), C["ark"], KR) + t(X(4200), Y(380), "czyste", 13, "middle"))
        if nr == 0:
            o.append(robot(poly, X, Y, srodki[1], m.wyciaganie(m.P)[0], 90, True))
        elif nr == 1:
            o.append(robot(poly, X, Y, 2250, m.wyciaganie(m.P)[-1], 90, True))
        else:
            o.append(robot(poly, X, Y, 2900, (600.0, -155.0), 0, True))
    o.append(legenda(40, 1290, [("kup", "szyny i kolumna, kupione"), ("druk", "wózek i ramię"), ("ark", "arkusz"),
                                ("wydruk", "wydruk"), ("mk4", "MK4")]))
    zapisz("uklad.svg", 1430, 1310, o)


def przekroj():
    sk = 0.62
    X = lambda y: 330 + y * sk
    Z = lambda z: 520 - z * sk

    def r(y0, z0, y1, z1, k, extra=KR):
        return (f'<rect x="{X(y0):.1f}" y="{Z(z1):.1f}" width="{(y1 - y0) * sk:.1f}" height="{(z1 - z0) * sk:.1f}" '
                f'fill="{C.get(k, k)}" {extra}/>')
    o = [t(40, 34, "Przekrój boczny: chwyt arkusza i skrajne położenia Z", 18, w="bold")]
    b = m.BLAT / 2
    o.append(r(0, -b, 930, b, "blat"))
    # drukarka
    P = m.P
    o += [r(P, b, P + 550, b + 45, "#eceef0"), r(P, b + 70, P + 241, b + 86, "#9aa0a8"), r(P, b + 88, P + 241, b + 91, "ark"),
          r(P + 285, b + 45, P + 325, b + 400, "mk4"), r(P + 160, b + 170, P + 285, b + 250, "#6b7078"),
          r(P + 95, b + 91, P + 145, b + 135, "wydruk")]
    # szyny i zacisk C
    for s in (1, -1):
        o.append(r(22, min(s * b, s * (b + 15)), 38, max(s * b, s * (b + 15)), "kup"))
        o.append(r(13, min(s * (b + 6), s * (b + 28)), 47, max(s * (b + 6), s * (b + 28)), "kup"))
        o.append(r(-45, min(s * (b + 28), s * (b + 45)), 60, max(s * (b + 28), s * (b + 45)), "druk"))
    o.append(r(-45, -b - 45, -28, b + 45, "druk"))
    o.append(r(-125, -400, -45, 600, "kup"))

    def ramie(z, pelne):
        ex = "" if pelne else 'fill-opacity="0.18" stroke="#1b7a94" stroke-dasharray="4 3"'
        k = KR if pelne else ex
        w = P - m.CHWYTAK
        zw = z + 100
        e = m.ik(0, w)[1][1]
        q = [r(-150, zw - 70, -72, zw + 70, "druk", k), r(-135, zw - 25, e + 30, zw + 15, "druk", k),
             r(min(e, w) - 30, zw + 18, max(e, w) + 25, zw + 58, "druk", k),
             r(w - 12, z - 6, w + 12, zw + 18, "druk", k), r(w - 20, z - 6, w + m.CHWYTAK, z + 10, "druk", k)]
        if pelne:
            q.append(r(e - 21, zw + 58, e + 21, zw + 96, "mk3", k))
        return "".join(q)
    o.append(ramie(b + 90, True))
    for z in (400, -400):
        o.append(f'<line x1="{X(-190):.0f}" y1="{Z(z):.0f}" x2="{X(-20):.0f}" y2="{Z(z):.0f}" stroke="#b3261e" stroke-width="2" stroke-dasharray="7 4"/>')
        o.append(t(X(-195), Z(z) + 5, f"{z:+d}".replace("-", "−"), 14, "end"))
    o.append(wymiar(X(-330), Z(0), X(-330), Z(400), "400", -8, 5, "end"))
    o.append(wymiar(X(-330), Z(0), X(-330), Z(-400), "400", -8, 5, "end"))
    o.append(wymiar(X(0), Z(-150), X(P), Z(-150), f"min. {P:.0f} do arkusza", 0, 20))
    o.append(wymiar(X(0), Z(-215), X(600), Z(-215), "600 zasięg w głąb", 0, 20))
    o.append(wymiar(X(-200), Z(-460), X(0), Z(-460), "200 do tyłu", 0, 20))
    o += [t(X(-40), Z(580), "kolumna 1000 mm, oś Z", 14), t(X(70), Z(-55), "szyny HGR15 nad i pod blatem", 14),
          t(X(P + 120), Z(b + 150), "wydruk", 13, "middle"), t(X(P + 305), Z(b + 410), "MK4", 14, "middle"),
          t(X(620), Z(-5), "blat", 14)]
    o.append(legenda(40, 880, [("kup", "kupione"), ("druk", "drukowane i rury alu"), ("mk3", "z MK3"), ("ark", "arkusz"), ("mk4", "MK4")]))
    zapisz("przekroj.svg", 960, 900, o)


uklad()
przekroj()
