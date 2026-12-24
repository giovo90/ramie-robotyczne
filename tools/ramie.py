"""Model obliczeniowy ramienia SCARA na szynie (wersja 2). mm, stopnie, Nm, N, kg.

Układ: x wzdłuż szyny, y w głąb stołu (y=0 to przednia krawędź blatu), z od poziomu
prowadnic w połowie grubości blatu. Kolumna stoi przed krawędzią (y<0).
Wartości z komentarzem "zał." są założeniami. Uruchomienie: python3 tools/ramie.py
"""
import math
from shapely.geometry import LineString, box
from shapely.affinity import rotate, translate

G = 9.81
# --- zadanie (użytkownik)
ZASIEG_PRZOD, ZASIEG_TYL, RUCH_Z = 600.0, 200.0, 400.0
M_WYDRUK, F_PRZOD, F_WYCIAG = 1.0, 18.0, 15.0      # zmierzone 24.12.2026
SZYNA, N_DRUK = 5000.0, 4
# --- geometria ramienia
L1 = L2 = 320.0
CHWYTAK = 80.0                                     # oś J3 -> przednia krawędź arkusza
J1 = (0.0, -110.0)
KOLUMNA = box(-150, -125, -70, -45)                # profil i wózek Z, z boku osi J1
RURA = 40.0
J2_MAX = 160.0
# --- arkusz i drukarka
ARK_X, ARK_Y = 254.0, 241.0                        # zał. z mk4-print-remover
M_ARK, M_STOPKA = 0.39, 0.06                       # 0,8 mm stali; do zważenia
MK4_X, MK4_Y = 500.0, 550.0
P = 345.0                                          # krawędź blatu -> przód arkusza w Y210
# --- masy, zał.
M_NARZ, M_CZL1, M_CZL2 = 0.35, 1.20, 0.95          # człon 2 z silnikiem J3 przy łokciu
M_WOZEK_Z, M_BAZA = 1.5, 9.0                       # M_BAZA: profil, szyna Z, zaciski, silniki, sterowanie
# --- napęd
M_SILNIK = 0.20                                    # silnik MK3, zał., do pomiaru
I12, ETA12, I3, ETA3 = 40.0, 0.90, 5.0, 0.95
BLAT = 40.0                                        # zał.


def ik(x, y, lok=1):
    dx, dy = x - J1[0], y - J1[1]
    r = math.hypot(dx, dy)
    c = (r * r - L1**2 - L2**2) / (2 * L1 * L2)
    if abs(c) > 1:
        return None
    j2 = math.acos(c)
    a = math.atan2(dy, dx) - lok * math.atan2(L2 * math.sin(j2), L1 + L2 * math.cos(j2))
    e = (J1[0] + L1 * math.cos(a), J1[1] + L1 * math.sin(a))
    return math.degrees(j2), e


def arkusz(x, y, kat=90.0):
    """Arkusz przed nadgarstkiem (x, y); kat = kierunek narzędzia od osi x."""
    a = box(CHWYTAK, -ARK_X / 2, CHWYTAK + ARK_Y, ARK_X / 2)
    return translate(rotate(a, kat, origin=(0, 0)), x, y)


def czlony(w, e):
    return (LineString([J1, e]).buffer(RURA / 2 + 5), LineString([e, w]).buffer(RURA / 2 + 5))


def sprawdz(w, kat=90.0, z_ark=True, lok=1):
    s = ik(*w, lok)
    if s is None:
        return "poza zasięgiem"
    j2, e = s
    if j2 > J2_MAX:
        return f"J2 {j2:.0f}° za duże"
    c1, c2 = czlony(w, e)
    if c1.intersects(KOLUMNA) or c2.intersects(KOLUMNA):
        return "człon-kolumna"
    if z_ark:
        a = arkusz(*w, kat)
        if a.intersects(KOLUMNA):
            return "arkusz-kolumna"
        if a.intersects(c1) or a.intersects(c2):
            return "arkusz-człon"
    return None


def wyciaganie(p, dx=0.0, n=60):
    """Tor nadgarstka po y: chwyt -> tył arkusza 15 mm przed przodem stołu."""
    y0 = p - CHWYTAK
    y1 = p - 15 - ARK_Y - CHWYTAK
    return [(dx, y0 + (y1 - y0) * i / n) for i in range(n + 1)]


def min_p():
    for p in range(150, 520, 5):
        if all(sprawdz(w) is None for w in wyciaganie(p)):
            return p


def moment_j1():
    """Najgorszy przypadek: chwytak 600 mm w głąb stołu, pełny ładunek."""
    w = (0.0, ZASIEG_PRZOD - CHWYTAK)
    r = w[1] - J1[1]
    lad = M_WYDRUK + M_ARK + M_STOPKA
    skl = [(lad, r + CHWYTAK + ARK_Y / 2), (M_NARZ, r), (M_CZL2, 0.62 * r), (M_CZL1, 0.25 * r)]
    return r, lad, skl


def ugiecie(skl, r, r_lad):
    i = (40**4 - 36**4) / 12
    ei = 70e3 * i
    return sum(sum(m * G * max(rr - x, 0) for m, rr in skl) * (r_lad - x) / ei * 5 for x in range(0, int(r), 5))


def main():
    print("ZASIĘG")
    r_max = L1 + L2
    print(f"  czubek chwytaka: {J1[1] + r_max + CHWYTAK:.0f} mm w głąb przy pełnym wyproście (wymagane {ZASIEG_PRZOD:.0f})")
    for x, y in ((0, ZASIEG_PRZOD - CHWYTAK), (200, -ZASIEG_TYL)):
        print(f"  nadgarstek x={x:.0f}, y={y:.0f}: {sprawdz((x, y), z_ark=False) or 'osiągalny'}")
    print(f"  najmniejszy odstęp krawędź blatu -> przód arkusza, przy którym arkusz da się wyciągnąć: {min_p()} mm")
    print(f"  głębokość blatu przy P={P:.0f}: co najmniej {P + MK4_Y:.0f} mm")

    print("\nWYCIĄGANIE ARKUSZA (baza ustawiona osią J1 na środku drukarki)")
    m12 = M_SILNIK * I12 * ETA12
    tor = wyciaganie(P)
    zle = {sprawdz(w) for w in tor} - {None}
    lev = []
    for w in tor:
        _, e = ik(*w)
        lev.append(abs(e[0] - w[0]))
    print(f"  kolizje w rzucie: {zle or 'brak'}; J2 {ik(*tor[0])[0]:.0f}° … {ik(*tor[-1])[0]:.0f}°")
    print(f"  moment J2 od {F_WYCIAG:.0f} N: {F_WYCIAG * min(lev) / 1000:.1f} … {F_WYCIAG * max(lev) / 1000:.1f} Nm; "
          f"dostępny {m12:.1f} Nm; zapas {m12 / (F_WYCIAG * max(lev) / 1000):.1f}x")
    print(f"  przełożenie 10:1 dałoby {M_SILNIK * 10 * 0.95:.1f} Nm, czyli za mało")

    print("\nŁADUNEK, CHWYTAK 600 mm W GŁĄB")
    r, lad, skl = moment_j1()
    mom = sum(m * rr for m, rr in skl) * G / 1000
    print(f"  ładunek {lad:.2f} kg (wydruk {M_WYDRUK:.1f} + arkusz {M_ARK:.2f} + stopka {M_STOPKA:.2f}); r nadgarstka {r:.0f} mm")
    print(f"  moment gnący na osi J1: {mom:.1f} Nm; łożyska J1 co 50 mm: {mom / 0.05:.0f} N")
    print(f"  ugięcie rur alu 40x40x2 w środku arkusza: {ugiecie(skl, r, skl[0][1]):.1f} mm")
    bez = sum(m * (rr / 1000)**2 for m, rr in skl) + lad * (ARK_X**2 + ARK_Y**2) / 12e6
    print(f"  bezwładność J1 {bez:.2f} kgm²; przy 1 rad/s² {bez:.1f} Nm, zapas {m12 / bez:.1f}x")
    b3 = lad * (((CHWYTAK + ARK_Y / 2) / 1000)**2 + (ARK_X**2 + ARK_Y**2) / 12e6)
    m3 = M_SILNIK * I3 * ETA3
    print(f"  J3: {m3:.2f} Nm, przy 4 rad/s² potrzeba {b3 * 4:.2f} Nm, zapas {m3 / (b3 * 4):.1f}x")
    for ma in (0.10, 0.24, 0.39):
        print(f"  arkusz {ma:.2f} kg odpowiada stali {ma / (ARK_X * ARK_Y * 7.85e-6):.2f} mm; zmiana momentu względem 0,39 kg: "
              f"{(ma - M_ARK) * G * skl[0][1] / 1000:+.1f} Nm")

    print("\nSZYNY (HGR15 na blacie i pod blatem, 2 wózki na szynę)")
    y_sz = 30.0
    def ramie_y(rr):
        return J1[1] + rr - y_sz
    msz = (sum(m * ramie_y(rr) for m, rr in skl) + M_WOZEK_Z * (-110 - y_sz) + M_BAZA * (-85 - y_sz)) * G / 1000
    mtyl = (M_BAZA * (85 + y_sz) + (M_WOZEK_Z + M_CZL1 + M_CZL2 + M_NARZ + lad) * (250 + y_sz)) * G / 1000
    h = BLAT + 2 * 18
    for n, mm in (("wychylenie do przodu", msz), ("do tyłu, środek mas ramienia y=-250", mtyl)):
        print(f"  {n}: moment {mm:.0f} Nm -> para sił {mm * 1000 / h:.0f} N na ramieniu {h:.0f} mm, {mm * 1000 / h / 2:.0f} N/wózek (C0 23 470 N)")
    luz = 0.02
    print(f"  każde {luz} mm luzu na szynach = {luz / h * (skl[0][1]):.2f} mm na końcu ramienia")

    mc = M_BAZA + M_WOZEK_Z + sum(m for m, _ in skl)
    f = mc * 0.5 + 15
    print(f"\nOŚ X\n  masa ruchoma {mc:.1f} kg; przy 0,5 m/s² i 15 N oporów: {f:.0f} N, {f * 0.1 / (2 * math.pi):.2f} Nm na kole 100 mm/obr.")
    print(f"  5 m przy 0,3 m/s: {5 / 0.3 + 0.3 / 0.5:.0f} s; 4 drukarki co 550 mm zajmują {4 * 550} mm, zostaje {SZYNA - 4 * 550:.0f} mm")

    print("\nOŚ Z (±400 mm)")
    mz = M_WOZEK_Z + sum(m for m, _ in skl)
    wz = 140
    print(f"  kolumna: 2 x {RUCH_Z:.0f} + wózek {wz} + końcówki 60 = {2 * RUCH_Z + wz + 60:.0f} mm; narzędzie wisi 100 mm niżej niż wózek, więc od -400 do +600 mm")
    for mu in (0.10, 0.15, 0.20):
        lam, ro = math.atan(3 / (math.pi * 10.5)), math.atan(mu / math.cos(math.radians(15)))
        mp = (mz * G + F_PRZOD) * 10.5 / 2000 * math.tan(lam + ro)
        print(f"  Tr12x3, µ={mu:.2f}: podnoszenie {mz:.1f} kg + {F_PRZOD:.0f} N: {mp:.3f} Nm; "
              f"{'samohamowna' if ro > lam else 'opada'}")
    nkr = 15.1e7 * 9.0 / 950**2 * 0.8
    print(f"  obroty krytyczne (80%) {nkr:.0f}/min; przy 600/min 30 mm/s, 800 mm w {800 / 30:.0f} s")
    ob = 20000 * 400 / (70e3 * 35e4) * skl[0][1]
    print(f"  skręcenie profilu 40x80 z wózkiem na +400 mm: {ob:.2f} mm na końcu ramienia")

    print("\nPRZEJŚCIE PRZEZ POZIOM BLATU (wszystko musi być przed krawędzią, y<0)")
    pusta = (620.0, -110.0)
    s = ik(*pusta)
    a = czlony(pusta, s[1])
    print(f"  puste, wzdłuż szyny: y {min(g.bounds[1] for g in a):.0f} … {max(g.bounds[3] for g in a):.0f} mm")
    # z arkuszem: narzędzie wzdłuż szyny (+x), człony prawie wyprostowane wzdłuż x
    w = (600.0, -155.0)
    for lok in (1, -1):
        s = ik(*w, lok)
        cz = czlony(w, s[1]); ar = arkusz(*w, 0.0)
        bl = sprawdz(w, 0.0, True, lok)
        print(f"  z arkuszem, ramię wzdłuż szyny (łokieć {lok:+d}): y {min([g.bounds[1] for g in cz] + [ar.bounds[1]]):.0f} … "
              f"{max([g.bounds[3] for g in cz] + [ar.bounds[3]]):.0f} mm, x do {ar.bounds[2]:.0f} mm; {bl or 'brak kolizji'}")


if __name__ == "__main__":
    main()
