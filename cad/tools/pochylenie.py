#!/usr/bin/env python3
"""Pochylenie chwytaka 15 stopni bez silnika: popychacz na wózku posuwu opiera się o śrubę zderzaka na widłach.
Ciężar zespołu pochyla przód w dół do śrub 15 stopni; ostatnie 17 mm cofania posuwu prostuje chwytak.
Układ narzędzia: x od osi J3 w stronę płyty, z w górę, z = 0 to spód płyty przy poziomym chwytaku.
Użycie: pochylenie.py ; wypisuje kąt w zależności od posuwu i siłę na popychaczu"""
import math
OS=(-35.,17.)                # oś pochylenia (x, z)
SRUBA=(-5.,-48.)             # czubek śruby zderzaka w układzie wideł
CZOLO=-45.                   # czoło popychacza względem posuwu
OPOR=(-86.4,30.)             # śruby 15 stopni w widłach (x, y)
KMAX=15.0; U0=40.0
def posuw(th):
    """Posuw, przy którym popychacz trzyma chwytak pod kątem th"""
    a=math.radians(th); return OS[0]-CZOLO+(SRUBA[0]-OS[0])*math.cos(a)-(SRUBA[1]-OS[1])*math.sin(a)
U1=posuw(KMAX)               # od tego posuwu pełne pochylenie, trzymają śruby 15 stopni
def theta(u):
    """Kąt pochylenia wymuszony wysunięciem posuwu u"""
    if u>=U1: return KMAX
    a,b=0.,KMAX
    for _ in range(40):
        m=(a+b)/2
        if posuw(m)<u: a=m
        else: b=m
    return (a+b)/2
def baza(p,th):
    """Punkt chwytaka p = (x, z) w układzie kołnierza J3 przy pochyleniu th (przód w dół)"""
    c,s=math.cos(math.radians(th)),math.sin(math.radians(th)); x,z=p[0]-OS[0],p[1]-OS[1]; return OS[0]+x*c+z*s, OS[1]-x*s+z*c
def sila(M,th,mi=0.15):
    """Siła posuwu [N] prostująca chwytak przy momencie M [N mm] od ciężaru względem osi pochylenia"""
    du=math.radians(1)*(-(SRUBA[0]-OS[0])*math.sin(math.radians(th))-(SRUBA[1]-OS[1])*math.cos(math.radians(th)))/math.radians(1)
    return M/du*(1+mi)
if __name__=='__main__':
    for u in (40,42,45,48,51,54,57,60,292): print(f'posuw {u}: pochylenie {theta(u):.1f}')
    print(f'prostowanie na odcinku {U1-U0:.1f} mm posuwu')
