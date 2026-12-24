#!/usr/bin/env python3
"""Film z cyklu: animacja.py built.json main.asm.txt KATALOG_ROBOCZY
Zapisuje siatki.json i klatki.json; obraz renderuje film.js (three.js w Chromium), składa ffmpeg.
Trajektorie są te same, które sprawdza kolizje.py."""
import sys,json,base64
import numpy as np
from robot import Robot,OSIE
from cykl import *
FPS=25; ZAP=0.12
def main(built,asm,out):
    r=Robot(built,asm); siatki={}; ciala=[]
    ref=lambda n:r.M0[n][:3,3]
    def dodaj(nazwa,n,grupa,D=np.zeros(3)):
        M=r.M0[n].copy(); M[:3,3]+=D; ciala.append(dict(n=nazwa,s=r.body[n],c=r.col[n],g=grupa,m=[round(float(v),4) for v in M.T.ravel()]))
    for n,k in r.body.items():
        if k not in siatki:
            P,I=r.shape[k]; siatki[k]=dict(p=base64.b64encode(P.astype('<f4').tobytes()).decode(),i=base64.b64encode(I.astype('<u4').tobytes()).decode())
        dodaj(n,n,r.grupa[n])
    a1=ref('arkusz_m1'); w4=ref('wydruk_p4'); a4=ref('arkusz_p4')
    X=DRUK[2]
    for tag,x in (('d',X),('p',POLKI[0])):
        for c in ('arkusz','stopka','nakladka'): dodaj(f'{c}_{tag}',f'{c}_m1','stale',np.array([x-a1[0],0,0]))
        dodaj(f'wydruk_{tag}','wydruk_p4','stale',np.array([x-a4[0],0,0]))
    kl=[]
    def klatka(q,opis,czesc,uk):
        T=r.T(q); kl.append(dict(o=opis,c=czesc,q={k:round(q[k],1) for k in OSIE},u=sorted(uk),
          t={k:[round(float(v),5) for v in M.T.ravel()] for k,M in T.items() if k!='stale'}))
    R={'arkusz_r','stopka_r','nakladka_r'}; W={'wydruk_r'}
    A=lambda t:{f'{c}_{t}' for c in ('arkusz','stopka','nakladka')}
    def film(lst,tytul,stan):
        f=lambda s:q(s) if 'phi' in s else s
        for _ in range(FPS): klatka(f(lst[0][1]),lst[0][0],tytul,stan(lst[0][3] if len(lst[0])>3 else None))
        for (na,a,*_),(nb,b,dt,co) in zip(lst,lst[1:]):
            a_,b_=f(a),f(b); m=round(dt*FPS)
            for i in range(1,m+1):
                s=i/m; s=s*s*(3-2*s); klatka({k:a_[k]+(b_[k]-a_[k])*s for k in a_},nb,tytul,stan(co))
            for _ in range(round(ZAP*FPS)): klatka(b_,nb,tytul,stan(co))
        for _ in range(FPS): klatka(b_,nb,tytul,stan(co))
    faza={'f':0,'p':None}
    def stan(co):
        if co!=faza['p']: faza['f']+=1; faza['p']=co
        f=faza['f']; u=set()                      # 0 start, 1 brudny jedzie, 2 oddany, 3 czysty jedzie, 4 oddany
        if f!=1: u|=R if f!=3 else set(); u|=W
        if f>=1 and f<4: u|=A('d')
        if f>=1: u|={'wydruk_d'}
        if f<2: u|=A('p')|{'wydruk_p'}
        if f>=3: u|={'arkusz_r1','stopka_r1','nakladka_r1'}
        return u
    film(cykl(2,0,1),'Wymiana arkusza: drukarka 3, półka 1, czysty arkusz z regału',stan)
    n1=len(kl)
    film(przejazd400(100),'Zakres pionowy ±400 mm',lambda co:A('d')|{'wydruk_d','wydruk_p'}|A('p'))
    json.dump(dict(siatki=siatki,ciala=ciala),open(out+'/siatki.json','w')); json.dump(dict(fps=FPS,ciecie=n1,klatki=kl),open(out+'/klatki.json','w'),ensure_ascii=False)
    print(len(kl),'klatek,',round(len(kl)/FPS,1),'s; cykl',round(n1/FPS,1),'s')
main(*sys.argv[1:4])
