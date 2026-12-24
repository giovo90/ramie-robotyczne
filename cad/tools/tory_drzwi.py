#!/usr/bin/env python3
"""Szuka przejazdów ramienia bez kolizji przed otwarciem, między dwoma chwytami haka i po otwarciu drzwi (RRT w przestrzeni osi X, J1, J2, J3).
Użycie: tory_drzwi.py built.json main.asm.txt ; zapisuje tory_drzwi.json, który czyta cykl.py"""
import time,json
from kolizje import *
V=['os_x','j1','j2','j3']; WAG=np.array([1/12.,.6,.5,.4]); LO=np.array([-2150,-95,-150,-170.]); HI=np.array([2480,100,150,170.])
SKP=set(ZAWSZE+tuple(GAB)+tuple(NIES)); ACT=[n for n in r.body if n not in SKP]
def wolne(v,st):
    Q=dict(st); Q.update(zip(V,v)); T=r.T(Q); bb={}; 
    for n in ACT:
        g=r.grupa[n]; bb[n]=SB[n] if g=='stale' else r.bb(n,T[g])
        if g!='stale' or n not in r.obj: r.place(n,T[g])
    mov=[n for n in ACT if r.grupa[n]!='stale' and r.grupa[n] not in DRZWI_O]; ost=[n for n in ACT if r.grupa[n]=='stale' or r.grupa[n] in DRZWI_O]; m=4.
    for i,a in enumerate(mov):
        for b in mov[i+1:]+ost:
            if r.grupa[a]==r.grupa[b] or (a,b) in STYK or (b,a) in STYK: continue
            mg=m if b in ost else 0
            if (bb[a][0]>bb[b][1]+mg).any() or (bb[b][0]>bb[a][1]+mg).any(): continue
            if fcl.collide(r.fcl(a),r.fcl(b),fcl.CollisionRequest(),fcl.CollisionResult()): return False
            if mg and r.grupa[a] in('j3','posuw','j2','j1') and r.grupa[b] in DRZWI_O and fcl.distance(r.fcl(a),r.fcl(b),fcl.DistanceRequest(),fcl.DistanceResult())<mg: return False
    return True
def odc(a,b,st,krok=1.6):
    n=max(1,int(np.abs((b-a)*WAG).max()/krok*1.0)); 
    return all(wolne(a+(b-a)*i/n,st) for i in range(1,n+1))
def rrt(A,B,st,czas=400,seed=0):
    rnd=np.random.default_rng(seed); t0=time.time(); tr=[([A],[-1]),([B],[-1])]
    lo=LO.copy(); hi=HI.copy(); lo[0]=min(A[0],B[0])-500; hi[0]=max(A[0],B[0])+700
    if odc(A,B,st): return [A,B]
    k=0
    while time.time()-t0<czas:
        c=rnd.uniform(lo,hi) if rnd.random()>.15 else tr[1-k][0][0]
        def rosnij(t,cel,ile):
            P,R=t; i=int(np.argmin([(((p-cel)*WAG)**2).sum() for p in P])); 
            for _ in range(ile):
                d=(cel-P[i])*WAG; L=np.linalg.norm(d); n=cel if L<12 else P[i]+(cel-P[i])*12/L
                if not odc(P[i],n,st): return i,False
                P.append(n); R.append(i); i=len(P)-1
                if L<12: return i,True
            return i,False
        i,_=rosnij(tr[k],c,1); j,ok=rosnij(tr[1-k],tr[k][0][i],60)
        if ok:
            def droga_(t,i):
                o=[]
                while i>=0: o.append(t[0][i]); i=t[1][i]
                return o
            a,b=droga_(tr[k],i)[::-1],droga_(tr[1-k],j); D=a+b[1:]; D=D if k==0 else D[::-1]
            for _ in range(150):
                if len(D)<3: break
                x,y=sorted(rnd.integers(0,len(D),2)); 
                if y-x>1 and odc(D[x],D[y],st): D=D[:x+1]+D[y:]
            return D
        k=1-k
    return None

def pun(s): Q=q(s); return np.array([Q[v] for v in V]),Q
def zadanie(a):
    n,ktory,seed=a; ka,w1,(p2,w2)=ETAPY[n]; G=DRZWI[n]['ucho']+53
    if ktory==0: A,B,al=przed(n),przy_uchu(n,0.,G,phi=90.,wx=w1),0.
    if ktory==1: A,B,al=przy_uchu(n,ka,G,phi=90.,wx=w1),przy_uchu(n,ka,G,phi=p2,wx=w2),ka
    if ktory==2: A,B,al=przy_uchu(n,KAT,G,phi=p2,wx=w2),przed(n),KAT
    A,_=pun(A); B,st=pun(B); st.update(d_x1=0.,d_h2d=0.); st['d_'+n]=al
    assert wolne(A,st) and wolne(B,st),(n,ktory,'koniec toru w kolizji')
    return f'{n}_{ktory}',[x.round(1).tolist() for x in rrt(A,B,st,seed=seed)]
if __name__=='__main__':
    with Pool(4) as po: W=dict(po.imap_unordered(zadanie,[(n,i,1) for n in DRZWI for i in range(3)]))
    json.dump(dict(sorted(W.items())),open(os.path.dirname(os.path.abspath(__file__))+'/tory_drzwi.json','w'),indent=1)
    for k,v in sorted(W.items()): print(k,len(v),'punktów')
