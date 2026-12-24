#!/usr/bin/env python3
"""Pochylenie chwytaka 15 stopni bez silnika: krzywka na policzku wideł i rolka na wózku posuwu.
Układ narzędzia: x od osi J3 w stronę płyty, z w górę, z = 0 to spód płyty przy poziomym chwytaku.
Użycie: pochylenie.py KATALOG_PROJEKTU ; zapisuje policzek_l.part.txt i policzek_p.part.txt"""
import math,sys
OS=(-35.,17.)                # oś pochylenia (x, z)
ROL=(15.,-38.); RR=8.0       # oś rolki względem wózka posuwu, promień łożyska 625
KMAX=15.0; U0,U1,U2=46.,160.,166.   # do U0 poziomo, od U1 pełne pochylenie (dalej trzyma oparcie poprzeczki), U2 koniec krzywki
def theta(u):
    """Kąt pochylenia wymuszony wysunięciem posuwu u"""
    s=min(1.,max(0.,(u-U0)/(U1-U0))); return KMAX*s*s*(3-2*s)
def baza(p,th):
    """Punkt chwytaka p = (x, z) w układzie kołnierza J3 przy pochyleniu th (przód w dół)"""
    c,s=math.cos(math.radians(th)),math.sin(math.radians(th)); x,z=p[0]-OS[0],p[1]-OS[1]; return OS[0]+x*c+z*s, OS[1]-x*s+z*c
def tor(u): return baza((u+ROL[0],ROL[1]),theta(u))
def krawedz(u,d=RR):
    a,b=tor(u-.05),tor(u+.05); t=(b[0]-a[0],b[1]-a[1]); L=math.hypot(*t); n=(-t[1]/L,t[0]/L); c=tor(u); return c[0]-n[0]*d,c[1]-n[1]*d
def oparcie(): return baza((-24,-26),KMAX),baza((12,-26),KMAX)     # spód poprzeczki korpusu przy 15 stopniach
def obrys(krzywka):
    a,b=oparcie(); pk=[(-72,45),(32,45),(32,32),(-22,32),(-22,7),(-38,7),(-38,a[1]+1),(a[0]-.5,a[1]),(b[0],b[1])]
    if krzywka:   # pas górny, szyja za poprzeczką, oparcie, krzywka, powrót dołem
        us=[34,40,U0]+[U0+(U1-U0)*i/28 for i in range(1,29)]+[U2]
        g=[krawedz(u) for u in us]; d=[krawedz(u,RR+(14 if u<U1 else 13)) for u in us[2:]]
        pk+=g+[(g[-1][0]+3,g[-1][1]-4),(d[-1][0]+2,d[-1][1])]+d[::-1]+[(10,-66)]
    else: pk+=[(6,-42),(6,-56)]
    return ', '.join(f'[{x:.2f}, {z:.2f}]' for x,z in pk+[(-56,-60),(-72,-44)])
def czesc(krzywka):
    n='Policzek z krzywką' if krzywka else 'Policzek bez krzywki'
    op='rolka na wózku posuwu toczy się po górnej krawędzi; przy cofaniu wózka krzywka podnosi chwytak z 15 stopni do poziomu, bez silnika' if krzywka else 'półka pod poprzeczką korpusu jest mechanicznym oparciem pochylenia 15 stopni'
    return f'''partdown 2
part "{n}" {{
  material "6061-T6"
  color "#c4c9cf"
  made by laser
  // why: {op}
  // Obrys liczy tools/pochylenie.py z kąta, położenia osi i zakresu posuwu ({U0:g} do {U1:g} mm). Układ jak w korpusie: x w stronę płyty, z = 0 to spód płyty
  param grubosc: length = 5 in 4..8 "Grubość blachy"
  sketch obrys on xz {{ o = polygon([{obrys(krzywka)}]) }}
  plyta = extrude(obrys, grubosc)
  os_pochylenia = hole(plyta.front, at: [{OS[0]:g}, {OS[1]:g}], d: 10.1)
  sruby = hole(plyta.front, at: [[-42, 39], [-5, 39], [26, 39]], d: 5.5)
  frame o = place(origin: [0, 0, 0], z: [0, 0, 1])
}}
'''
if __name__=='__main__':
    for n,k in(('policzek_l',1),('policzek_p',0)): open(f'{sys.argv[1]}/{n}.part.txt','w').write(czesc(k))
    for u in(40,46,80,103,130,160,292): x,z=tor(u); print(f'posuw {u}: pochylenie {theta(u):.1f}, rolka x={x:.0f} z={z:.0f}, ramię {x-OS[0]:.0f} mm')
