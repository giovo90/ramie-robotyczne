#!/usr/bin/env python3
"""Film z cyklu: animacja.py built.json main.asm.txt KATALOG_ROBOCZY
Zapisuje siatki.json i klatki.json; obraz renderuje film.js (three.js w Chromium), składa ffmpeg.
Trajektorie są te same, które sprawdza kolizje.py."""
import sys,json,base64,re
import numpy as np
from robot import Robot,OSIE,DRZWI_O
from cykl import *
FPS=25; ZAP=0.12
OSP={'prow_x':('os_x',(1,0,0)),'prow_z':('os_z',(0,0,1)),'prow_u':('posuw',None)}      # która oś ciągnie prowadnik
def prowadniki(r,asm):
    """Prowadniki kablowe: ogniwa ustawia film.js, tu wymiary i kierunek ciągnięcia w osi x prowadnika"""
    t=open(asm).read(); out=[]
    for n,(o,k) in OSP.items():
        a=dict(r=38.,szer=40.,wys=20.,podzialka=30.); a.update({x:float(v) for x,v in re.findall(r'(\w+): ([-\d.]+) mm',re.search(rf'use {n} = part\((.*)\)',t)[1])})
        x=r.M0[n][:3,0]; w=np.array(k,float) if k else (r.M0['belka'][:3,0]*np.sign(r.M0['belka'][:3,0]@(r.M0['korpus'][:3,0])))
        out.append(dict(n=n,g=r.grupa[n],o=o,zn=float(np.sign(x@w)),q0=r.q0[o],c=r.col[n],m=[round(float(v),4) for v in r.M0[n].T.ravel()],**{k_:a[k_] for k_ in('staly','ruchomy','r','szer','wys','podzialka')}))
    return out
def main(built,asm,out):
    r=Robot(built,asm); siatki={}; ciala=[]
    ref=lambda n:r.M0[n][:3,3]
    def dodaj(nazwa,n,grupa,D=np.zeros(3)):
        M=r.M0[n].copy(); M[:3,3]+=D; ciala.append(dict(n=nazwa,s=r.body[n],c=r.col[n],g=grupa,m=[round(float(v),4) for v in M.T.ravel()]))
    b=lambda P:base64.b64encode(np.array(P,'<f4').tobytes()).decode()
    # istniejący stół, tylko tło filmu
    V=[[x,y,z_] for x in(-2600,2600) for y in(0,900) for z_ in(858,890)]; siatki['blat']=dict(p=b(V),i=base64.b64encode(np.array([0,1,3,0,3,2,4,6,7,4,7,5,0,4,5,0,5,1,2,3,7,2,7,6,0,2,6,0,6,4,1,5,7,1,7,3],'<u4').tobytes()).decode())
    ciala.append(dict(n='blat',s='blat',c='#c9a878',g='stale',m=np.eye(4).ravel().tolist()))
    for n,k in r.body.items():
        if n in OSP: continue
        if k not in siatki:
            P,I=r.shape[k]; siatki[k]=dict(p=base64.b64encode(P.astype('<f4').tobytes()).decode(),i=base64.b64encode(I.astype('<u4').tobytes()).decode())
        dodaj(n,n,r.grupa[n])
    DR,PO='x1','polka_1'; aw=ref('arkusz_x1'); w4,a4=ref('wydruk_p4'),ref('arkusz_p4')
    def kopia(nazwa,n,M,grupa): ciala.append(dict(n=nazwa,s=r.body[n],c=r.col[n],g=grupa,m=[round(float(v),4) for v in M.T.ravel()]))
    # płyta X1 na tacy, wydruk na stole drukarki, brudna płyta na półce
    M=r.M0['arkusz_r'].copy(); kopia('plyta_n','arkusz_x1',M,r.grupa['arkusz_r'])
    def wydr(nazwa,o): D=np.array([o[0]-a4[0],o[1]-a4[1]-32,o[2]-a4[2]]); dodaj(nazwa,'wydruk_p4','stale',D)
    wydr('wydruk_d',aw); st=STACJE[PO]; op=np.array([st['x'],st['y'],st['T']]); wydr('wydruk_p',op)
    for c in('arkusz','zaczep'): dodaj(f'{c}_p',f'{c}_x1','stale',op-aw)
    kl=[]
    def klatka(q,opis,czesc,uk):
        T=r.T(q); O=T[r.grupa['korpus']]@r.M0['belka']; kl.append(dict(p=[round(float(v),1) for v in O[:3,3]],o=opis,c=czesc,q={k:round(q[k],1) for k in OSIE+DRZWI_O},u=sorted(uk),
          t={k:[round(float(v),5) for v in M.T.ravel()] for k,M in T.items() if k!='stale'}))
    R={'plyta_n','zaczep_r'}; W={'wydruk_r'}; Z={'arkusz_r'}
    def film(lst,tytul,stan):
        f=lambda s:q(s) if 'phi' in s else s; n0=len(kl)
        for _ in range(FPS): klatka(f(lst[0][1]),lst[0][0],tytul,stan(lst[0][3] if len(lst[0])>3 else None))
        for (na,a,*_),(nb,b,dt,co) in zip(lst,lst[1:]):
            b_=f(b); m=max(1,round(dt*FPS))
            for nb_,co_,_,Q in droga([(na,a,0,None),(nb,b,dt,co)],m): klatka(Q,nb,tytul,stan(co))
            for _ in range(0 if 'drzwi' in nb or dt<.2 else round(ZAP*FPS)): klatka(b_,nb,tytul,stan(co))
        for _ in range(FPS): klatka(b_,nb,tytul,stan(co))
    faza={'f':0,'p':None}
    def stan(co):
        if co!=faza['p']: faza['f']+=1; faza['p']=co
        f=faza['f']; u=set()                      # 0 start, 1 brudny jedzie, 2 oddany, 3 czysty jedzie, 4 oddany
        u|=Z
        if f not in(1,3): u|=R
        if f!=1: u|=W
        if 1<=f<4: u|={'arkusz_x1','zaczep_x1'}
        if f>=1: u|={'wydruk_d'}
        if f<2: u|={'arkusz_p','zaczep_p','wydruk_p'}
        if f>=3: u|={'arkusz_r2','zaczep_r2'}
        return u
    film(wymiana(DR,PO,'regal',2),'Bambu X1: otwarcie drzwi, brudna płyta na półkę 1, czysta z regału, zamknięcie drzwi',stan)
    n1=len(kl)
    film(przejazd400(100),'Zakres pionowy ±400 mm',lambda co:{'plyta_n','wydruk_d','wydruk_p','arkusz_p','zaczep_p'})
    json.dump(dict(siatki=siatki,ciala=ciala,prowadniki=prowadniki(r,asm)),open(out+'/siatki.json','w')); json.dump(dict(fps=FPS,ciecie=n1,klatki=kl),open(out+'/klatki.json','w'),ensure_ascii=False)
    print(len(kl),'klatek,',round(len(kl)/FPS,1),'s; cykl',round(n1/FPS,1),'s')
main(*sys.argv[1:4])
