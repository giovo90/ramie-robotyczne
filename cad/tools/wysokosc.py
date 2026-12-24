#!/usr/bin/env python3
"""Największa wysokość wydruku, przy której pochylona płyta wychodzi z drukarki bez kolizji. Wydruk = prostopadłościan na całej płycie.
Użycie: wysokosc.py built.json main.asm.txt"""
from kolizje import *
MK=['mk4_1']
def licz(a):
    st,typ,H=a; b_,g_=PLYTY[typ][:2]; A,B=pudlo(0,g_,b_/2,.02,.5),pudlo(5,g_-4,min(b_/2-5,162),.6,H); n='pl_t'; k='test'
    r.shape[n]=(np.vstack([A[0],B[0]]),np.vstack([A[1],B[1]+8])); r.body[k]=n; r.grupa[k]='plyta'; r.M0[k]=r.M0['arkusz_r'].copy(); r.obj.pop(k,None)
    D={'dx' if st=='x1' else 'dh':KAT} if st in DRZWI else {}; d=[x for x in pobierz(st,'','t',**D) if x[3]]; zle=set()
    for nb,co,s,q_ in droga(d,6):
        T=r.T(q_); r.place(k,T['plyta'])
        r.place(st,np.eye(4)); res=fcl.CollisionResult(); fcl.collide(r.fcl(k),r.fcl(st),fcl.CollisionRequest(num_max_contacts=5,enable_contact=True),res)
        if any(c.penetration_depth>.3 for c in res.contacts): zle.add(nb)
    return st,H,sorted(zle)
if __name__=='__main__':
    with Pool(4) as p: W=p.map(licz,[(s,STACJE[s]['ark'],H) for s in('mk4_1','x1','h2d') for H in range(60,331,10)],chunksize=1)
    for s in('mk4_1','x1','h2d'):
        ok=[H for t,H,z in W if t==s and not z]; zl=[(H,z) for t,H,z in W if t==s and z]; print(s,'bez kolizji do',max([H for H in ok if not zl or H<zl[0][0]],default=0),'mm; dalej:',zl[:1])
