#!/usr/bin/env python3
"""Kontrola kolizji 3D na pełnych siatkach. Użycie: kolizje.py built.json main.asm.txt"""
import sys
from multiprocessing import Pool
from robot import *
from cykl import *
r=Robot(sys.argv[1],sys.argv[2])
NIES=['arkusz_r','stopka_r','nakladka_r','wydruk_r']
# największy wydruk 240 x 230 x 200 mm na niesionym arkuszu
def gabaryt():
    lo,hi=np.array([5.,-115,0.05]),np.array([238.,115,200.]); P=np.array([[x,y,z] for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])])
    I=np.array([[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]])
    r.shape['box']=(P,I); r.body['gabaryt']='box'; r.grupa['gabaryt']='posuw'; M=r.M0['arkusz_r'].copy(); M[2,3]+=0.5; r.M0['gabaryt']=M
gabaryt()
SB={n:r.bb(n,np.eye(4)) for n in r.body if r.grupa[n]=='stale'}
def pary(q_,niesie,skip,styk):
    T=r.T(q_); bb={}; act=[n for n in r.body if n not in skip and (niesie or n not in NIES+['gabaryt'])]
    for n in act:
        g=r.grupa[n]
        bb[n]=SB[n] if g=='stale' else r.bb(n,T[g]); 
        if g!='stale' or n not in r.obj: r.place(n,T[g])
    mov=[n for n in act if r.grupa[n]!='stale']; out=[]
    for i,a in enumerate(mov):
        for b in mov[i+1:]+[n for n in act if r.grupa[n]=='stale']:
            if r.grupa[a]==r.grupa[b] or (a,b) in styk or (b,a) in styk: continue
            if (bb[a][0]>bb[b][1]).any() or (bb[b][0]>bb[a][1]).any(): continue
            res=fcl.CollisionResult(); fcl.collide(r.fcl(a),r.fcl(b),fcl.CollisionRequest(num_max_contacts=10,enable_contact=True),res)
            if res.is_collision: out.append((a,b,max(c.penetration_depth for c in res.contacts),tuple(np.round(res.contacts[0].pos).tolist())))
    return out
q0=dict(r.q0); STYK={(a,b) for a,b,*_ in pary(q0,True,('gabaryt',),set())}
def zad(arg):
    nazwa,kroki,skip,dod,n=arg; zle={}; k=0; mies=False
    for nb,co,s,q_ in droga(kroki,n):
        k+=1
        for a,b,d,p in pary(q_,bool(co),skip if co else skip[:0] if 'Zabierak' in nb or 'Dojazd' in nb else skip,STYK|dod):
            key=(nb,a,b)
            if key not in zle or d>zle[key][0]: zle[key]=(round(d,2),p)
    return nazwa,k,zle
if __name__=='__main__':
    print('Pary stykające się z zasady (łożyska, taca):',', '.join('/'.join(s) for s in sorted(STYK)))
    Z=[]
    ark=('arkusz_r','stopka_r','nakladka_r','gabaryt','wydruk_r')
    for d in range(4):
        ob=() if d==2 else (f'arkusz_m{d+1}',f'stopka_m{d+1}',f'nakladka_m{d+1}')
        cel={(a,b) for a in ark for b in (f'mk4_{d+1}','polka_1','regal_l','regal_p')}   # styk w miejscu docelowym
        c=cykl(d,0,1); i=[j for j,s in enumerate(c) if 'regał' in s[0]][0]
        Z.append((f'Drukarka {d+1} -> półka 1',c[:i],ob,cel,14)); Z.append((f'Regał -> drukarka {d+1}',c[i-1:],ob+('arkusz_r1','stopka_r1','nakladka_r1','gabaryt','wydruk_r'),cel,14))
    for p in (1,2):
        cel={(a,b) for a in ark for b in ('mk4_4',f'polka_{p+1}')}; c=cykl(3,p,1); i=[j for j,s in enumerate(c) if 'regał' in s[0]][0]
        Z.append((f'Drukarka 4 -> półka {p+1}',c[:i],('arkusz_m4','stopka_m4','nakladka_m4'),cel,14))
    for x in (100,-1975+500,1700): Z.append((f'Przejazd +-400 mm, baza x={x}',przejazd400(x),(),set(),40))
    stat=lambda n,s:(n,[(n,s,0,None),(n,s,0,'brudny')],(),set(),1)
    Z.append(stat('Zasięg 600 mm w głąb, T=+400',S(250,ZR+250,wx=0,wy=529))); Z.append(stat('Zasięg 200 mm do tyłu',S(0,ZR+100,wx=560,wy=-200,phi=0)))
    ok=True
    with Pool(4) as pool:
        for nazwa,k,zle in pool.imap(zad,Z):
            print(f'{nazwa}: {k} położeń, kolizje: {len(zle)}'); ok&=not zle
            for kk,v in zle.items(): print('    ',*kk,*v)
    print('WYNIK:','bez kolizji' if ok else 'są kolizje'); sys.exit(not ok)
