"""Model obliczeniowy ramienia SCARA. Wymiary w mm, kąty w stopniach, momenty w Nm.

Układ: x w prawo, y w głąb drukarki, y=0 to przednia krawędź arkusza przy stole w Y210.
Wszystkie masy, moment silnika i wymiary drukarki są założeniami do sprawdzenia.
Uruchomienie: python3 tools/ramie.py (wymaga shapely)
"""
import math
from shapely.geometry import LineString, Polygon, box
from shapely.affinity import rotate, translate

G = 9.81
# --- geometria ramienia
L1 = L2 = 200.0
CHWYTAK = 80.0            # oś nadgarstka -> przednia krawędź arkusza
R_CHWYT = 390.0           # zasięg w chwili chwytania
BAZA = (0.0, -(R_CHWYT + CHWYTAK))
SZER_CZLONU = 50.0
KOLUMNA = box(-110, -175, 110, -80)   # względem osi J1: pręty, śruby, mocowania
OFFSET = 120.0            # oś J1 -> środek kolumny
N_PRET, ROZST_LOZ, SKOK_Z = 4, 90.0, 180.0
# --- arkusz i drukarka (założenia z mk4-print-remover)
ARK_X, ARK_Y, ARK_T = 254.0, 241.0, 0.8
Y_DYSZA, D_EKSTR = 225.0, 65.0
SKOK_STOLU = 214.0        # Y210 -> Y-4
# --- masy [kg] i promienie środków mas przy pełnym wysięgu [mm]
M_ARKUSZ = ARK_X * ARK_Y * ARK_T * 7.85e-6
M_STOPKA, M_WYDRUK = 0.06, 0.50
M_CHWYTAK, M_CZLON1, M_CZLON2, M_WOZEK = 0.35, 0.55, 0.65, 0.90
# --- napęd
M_SILNIK = 0.20           # Nm, założenie z mk4-print-remover
I12, I3, ETA = 10.0, 5.0, 0.95
F_SCIAG = 30.0            # N, maks. siła ściągania arkusza (kryterium testu 2)


def ik(x, y):
    """Łokieć zawsze po tej samej stronie. Zwraca J1 (od +y, dodatnio w lewo) i J2."""
    dx, dy = x - BAZA[0], y - BAZA[1]
    r = math.hypot(dx, dy)
    j2 = math.acos((r * r - L1**2 - L2**2) / (2 * L1 * L2))
    kier = math.atan2(-dx, dy)
    j1 = kier - math.atan2(L2 * math.sin(j2), L1 + L2 * math.cos(j2))
    return math.degrees(j1), math.degrees(j2)


def punkty(j1, j2):
    a, b = math.radians(j1), math.radians(j1 + j2)
    ex, ey = BAZA[0] - L1 * math.sin(a), BAZA[1] + L1 * math.cos(a)
    return BAZA, (ex, ey), (ex - L2 * math.sin(b), ey + L2 * math.cos(b))


def biegun(r, fi):
    f = math.radians(fi)
    return BAZA[0] - r * math.sin(f), BAZA[1] + r * math.cos(f)


def arkusz(r, fi):
    """Arkusz trzymany promieniowo: przednia krawędź CHWYTAK mm za nadgarstkiem."""
    p = box(-ARK_X / 2, r + CHWYTAK, ARK_X / 2, r + CHWYTAK + ARK_Y)
    return translate(rotate(p, fi, origin=(0, 0)), *BAZA)


def seg(p, q, n=60):
    return [(p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n) for i in range(n + 1)]


R_OBROT = 250.0
BRUDNY = (200.0, 90.0)    # (r, fi) stojaka na arkusz z wydrukiem, lewa strona
CZYSTY = (300.0, -55.0)   # stojak czystych arkuszy, prawa strona
SCIEZKA = {
    "wyjęcie arkusza": (seg((R_CHWYT, 0), (R_OBROT, 0)), True),
    "obrót do stojaka brudnego": (seg((R_OBROT, 0), BRUDNY), True),
    "przejazd do czystego": (seg((BRUDNY[0] - 60, BRUDNY[1]), (CZYSTY[0] - 60, CZYSTY[1])) + seg((CZYSTY[0] - 60, CZYSTY[1]), CZYSTY), False),
    "czysty przed stół": (seg(CZYSTY, (R_OBROT, 0)), True),
    "wsunięcie nad stół": (seg((R_OBROT, 0), (R_CHWYT, 0)), True),
}
# Głowica zajmuje pas y > dysza - D_EKSTR; portal i rama leżą dalej.
GLOWICA = box(-210, Y_DYSZA - D_EKSTR, 210, 500)
KOL = translate(KOLUMNA, *BAZA)


def kolizje():
    zakres1, zakres2, zakres3 = [], [], []
    for nazwa, (pkt, z_ark) in SCIEZKA.items():
        zle, luz_g, luz_k = [], 1e9, 1e9
        for r, fi in pkt:
            x, y = biegun(r, fi)
            j1, j2 = ik(x, y)
            zakres1.append(j1); zakres2.append(j2); zakres3.append(fi - j1 - j2)
            b, e, w = punkty(j1, j2)
            assert math.dist(w, (x, y)) < 1e-6
            c1 = LineString([b, e]).buffer(SZER_CZLONU / 2)
            c2 = LineString([e, w]).buffer(SZER_CZLONU / 2)
            elementy = [c1, c2] + ([arkusz(r, fi)] if z_ark else [])
            luz_k = min([luz_k] + [g.distance(KOL) for g in elementy])
            if z_ark:
                a = elementy[-1]
                if "obrót" in nazwa or "czysty" in nazwa:
                    luz_g = min(luz_g, a.distance(GLOWICA))
                if a.intersects(c1) or a.intersects(c2):
                    zle.append((r, fi, "arkusz-człon"))
            if any(g.intersects(KOL) for g in elementy):
                zle.append((round(r), round(fi), "kolumna"))
        opis = f"; do głowicy {luz_g:.0f} mm" if luz_g < 1e8 else ""
        print(f"  {nazwa}: {'KOLIZJA ' + str(zle[:2]) if zle else 'brak kolizji'}; do kolumny {luz_k:.0f} mm{opis}")
    for n, z in (("J1", zakres1), ("J2", zakres2), ("J3", zakres3)):
        print(f"  {n}: {min(z):.0f}° … {max(z):.0f}°")
    a, b = arkusz(*BRUDNY), arkusz(*CZYSTY)
    print(f"  stojak brudny x od {a.bounds[0]:.0f}, stojak czysty x do {b.bounds[2]:.0f}, y do {b.bounds[3]:.0f}; "
          f"odstęp arkuszy na stojakach {a.distance(b):.0f} mm")


def main():
    print("KINEMATYKA I KOLIZJE (rzut z góry)")
    kolizje()

    m_lad = M_ARKUSZ + M_STOPKA + M_WYDRUK
    r_lad = R_CHWYT + CHWYTAK + ARK_Y / 2
    skl = [(m_lad, r_lad), (M_CHWYTAK, R_CHWYT), (M_CZLON2, 250), (M_CZLON1, 90)]
    masa = sum(m for m, _ in skl) + M_WOZEK
    mom = sum(m * (r + OFFSET) for m, r in skl) * G / 1000 + M_WOZEK * G * 0.06
    print(f"\nOBCIĄŻENIE\n  arkusz {M_ARKUSZ:.2f} kg, ładunek razem {m_lad:.2f} kg, masa na windzie {masa:.1f} kg")
    print(f"  moment gnący na kolumnie {mom:.1f} Nm (bez siły odrywania)")
    for f in (0, 30):
        m = mom + f * (R_CHWYT + CHWYTAK + OFFSET) / 1000
        lad = m / (ROZST_LOZ / 1000) / N_PRET
        ei = 200e3 * math.pi * 8**4 / 64
        teta = m * 1000 / N_PRET * 290 / (12 * ei)
        i_cz = (50 * 60**3 - 42 * 52**3) / 12
        ei_cz = 2000 * i_cz
        m_lok = [(mm, rr) for mm, rr in skl]
        if f:
            m_lok = m_lok + [(f / G, R_CHWYT + CHWYTAK)]
        # ugięcie członów: całka M(x)*(r_lad-x)/EI
        ug = 0.0
        for x in range(0, int(R_CHWYT), 5):
            mx = sum(mm * G * max(rr - x, 0) for mm, rr in m_lok)
            ug += mx * (r_lad - x) / ei_cz * 5
        print(f"  odrywanie {f:2d} N: moment {m:.1f} Nm, LM8UU {lad:.0f} N/szt., ugięcie w środku arkusza: "
              f"pręty {teta * (r_lad + OFFSET):.1f} mm + człony {ug:.1f} mm")

    m_max = mom + F_SCIAG * (R_CHWYT + CHWYTAK + OFFSET) / 1000
    print(f"  skok windy {SKOK_Z:.0f} mm; podstawa 280 mm bez przykręcenia wymagałaby {m_max / G / 0.14:.0f} kg balastu")

    print("\nWINDA (2x Tr8x8, µ=0,1…0,2)")
    d2, p = 7.0, 8.0
    for mu in (0.10, 0.20):
        lam, ro = math.atan(p / (math.pi * d2)), math.atan(mu / math.cos(math.radians(15)))
        udz = 2 * M_SILNIK / (d2 / 2000 * math.tan(lam + ro))
        opad = masa * G / 2 * d2 / 2 * math.tan(lam - ro)
        print(f"  µ={mu}: udźwig {udz / G:.0f} kg, moment samoczynnego opadania {opad:.0f} mNm/silnik")

    print("\nPRZEGUBY")
    m12 = M_SILNIK * I12 * ETA
    m3 = M_SILNIK * I3 * ETA
    print(f"  moment dostępny J1, J2: {m12:.1f} Nm; J3: {m3:.2f} Nm")
    jbezw = sum(m * (r / 1000)**2 for m, r in skl) + m_lad * (ARK_X**2 + ARK_Y**2) / 12e6
    for al in (1.0, 2.0):
        print(f"  J1 rozpęd {al:.0f} rad/s² przy pełnym wysięgu: {jbezw * al:.2f} Nm, zapas {m12 / (jbezw * al):.1f}x")
    lad3 = m_lad * ((CHWYTAK + ARK_Y / 2) / 1000)**2 + m_lad * (ARK_X**2 + ARK_Y**2) / 12e6
    print(f"  J3 rozpęd 4 rad/s²: {lad3 * 4:.2f} Nm, zapas {m3 / (lad3 * 4):.1f}x")
    for r in (390, 350, 300, 200):
        j1, j2 = ik(*biegun(r, 0))
        h = L1 * abs(math.sin(math.radians(j1)))
        print(f"  trzymanie {F_SCIAG:.0f} N wzdłuż ramienia, r={r}: J2 {F_SCIAG * h / 1000:.2f} Nm, "
              f"J1 {F_SCIAG * 5 / 1000:.2f} Nm (5 mm mimośrodu)")
    print(f"  siła boczna na nadgarstku przy r=400: {m12 / 0.4:.1f} N")
    elek = math.degrees(math.asin(0.5))
    print(f"  rozdzielczość: pełny krok {1.8 / I12:.2f}° = {math.radians(1.8 / I12) * 400:.2f} mm przy r=400; "
          f"1/16 kroku {math.radians(1.8 / I12 / 16) * 400:.2f} mm; "
          f"odchyłka przy 50% momentu {math.radians(elek / 50 / I12) * 400:.2f} mm")

    print("\nPASKI GT2 (otwarte, końce w kole biernym)")
    for n, zeb, c in (("J1", 160, 85), ("J2", 160, 150), ("J3", 80, 150)):
        R, rr = zeb * 2 / (2 * math.pi), 16 * 2 / (2 * math.pi)
        a = math.asin((R - rr) / c)
        dl = 2 * c * math.cos(a) + R * (math.pi + 2 * a) + rr * (math.pi - 2 * a)
        print(f"  {n}: 16T:{zeb}T, koło ø{2 * R:.0f} mm, rozstaw osi {c} mm, pasek ok. {dl:.0f} mm + 40 mm na zaciski")

    print("\nDLA PORÓWNANIA: ramię przegubowe 6-osiowe o tym samym zasięgu i ładunku")
    ms = sum(m * r for m, r in skl) * G / 1000
    print(f"  stały moment barku {ms:.1f} Nm, przełożenie dla zapasu 2x: {2 * ms / (M_SILNIK * 0.8):.0f}:1")


if __name__ == "__main__":
    main()
