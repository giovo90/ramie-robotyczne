#!/usr/bin/env python3
"""Niezależne sprawdzenie sztywności i naprężeń: siatka gmsh (tet P2) + scikit-fem, sprężystość liniowa.
Wejście: pliki STEP części z modelu. Wynik: podatności kątowe [rad/Nmm] i naprężenie zastępcze przy obciążeniu z testów.
Użycie: mes.py KATALOG_STEP [część]"""
import sys,json,numpy as np,gmsh,os
from multiprocessing import Pool
from skfem import *
from skfem.helpers import *
from scipy.sparse.linalg import cg, spsolve
from scipy.spatial import cKDTree
EP='druk'; EA=69000.      # aluminium
# Wydruk 6 obrysów / 20 %: warstwa 2.7 mm przy każdej powierzchni (także w kanałach) jest pełna, w środku kratka
SKORUPA=2.7; E_PELNY=1700.; E_RDZEN=120.     # MPa, PETG pełny między liniami i kratka 20 % (wykładnik 1.6)
def siatka(fn,h):
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); gmsh.model.occ.importShapes(fn); gmsh.model.occ.synchronize()
    gmsh.option.setNumber('Mesh.MeshSizeMax',h); gmsh.option.setNumber('Mesh.MeshSizeMin',h/3); gmsh.option.setNumber('Mesh.MeshSizeFromCurvature',6); gmsh.option.setNumber('Mesh.Algorithm3D',10)
    gmsh.model.mesh.generate(3); t,c,_=gmsh.model.mesh.getNodes(); X=c.reshape(-1,3); _,_,en=gmsh.model.mesh.getElements(3); idx={int(a):i for i,a in enumerate(t)}
    T=np.array([idx[int(a)] for a in en[0]]).reshape(-1,4); u,inv=np.unique(T,return_inverse=True); bb=gmsh.model.getBoundingBox(-1,-1); gmsh.finalize()
    return MeshTet(X[u].T,inv.reshape(-1,4).T),bb
def licz(fn,h,E,zam,obc,F,M,c,nu=0.35,para=None):
    """zam, obc: predykaty na środkach ścian (x,y,z); F [N], M [Nmm] względem punktu c"""
    m,bb=siatka(fn,h); el=ElementVector(ElementTetP2()); ib=Basis(m,el,intorder=4)
    xq=ib.global_coordinates().value
    if E=='druk':
        b0=m.boundary_facets(); P=m.p[:,m.facets[:,b0]]; n_=8; bar=np.array([(i,j,n_-i-j) for i in range(n_+1) for j in range(n_+1-i)])/n_
        od=cKDTree(np.einsum('dvf,bv->bfd',P,bar).reshape(-1,3)).query(xq.reshape(3,-1).T,workers=4)[0].reshape(xq.shape[1:]); Eq=np.where(od<SKORUPA,E_PELNY,E_RDZEN)
    else: Eq=np.full(xq.shape[1:],E)
    mu,la=Eq/2/(1+nu),Eq*nu/(1+nu)/(1-2*nu)
    @BilinearForm
    def a(u,v,w): return 2*w['mu']*ddot(sym_grad(u),sym_grad(v))+w['la']*div(u)*div(v)
    K=a.assemble(ib,mu=mu,la=la); bf=m.boundary_facets(); mid=m.p[:,m.facets[:,bf]].mean(1); fz=bf[zam(*mid)]; fo=bf[obc(*mid)]
    assert len(fz) and len(fo),(fn,len(fz),len(fo),bb)
    fb=FacetBasis(m,el,facets=fo,intorder=4); c=np.array(c,float); c0=c[:,None,None]
    def trak(f):
        return LinearForm(lambda v,w: dot(f(w.x),v)).assemble(fb)
    X=fb.global_coordinates().value; dx=fb.dx; A=dx.sum()
    # baza obciążeń: 3 siły równomierne + 3 pola momentowe; rozwiązujemy na zadane F i M
    pola=[lambda x,i=i: np.stack([np.ones_like(x[0])*(j==i) for j in range(3)]) for i in range(3)]+[lambda x,i=i: np.cross(np.eye(3)[i],(x-c0),axis=0) if False else np.stack([ (np.eye(3)[i][1]*(x-c0)[2]-np.eye(3)[i][2]*(x-c0)[1]),(np.eye(3)[i][2]*(x-c0)[0]-np.eye(3)[i][0]*(x-c0)[2]),(np.eye(3)[i][0]*(x-c0)[1]-np.eye(3)[i][1]*(x-c0)[0])]) for i in range(3)]
    G=np.zeros((6,6))
    for k,f in enumerate(pola):
        t=f(X); r=X-c0; G[:3,k]=(t*dx).sum((1,2)); mm=np.stack([r[1]*t[2]-r[2]*t[1],r[2]*t[0]-r[0]*t[2],r[0]*t[1]-r[1]*t[0]]); G[3:,k]=(mm*dx).sum((1,2))
    al=np.linalg.solve(G,np.r_[F,M]); b=sum(ai*trak(f) for ai,f in zip(al,pola))
    if para:   # moment jako para sił łożysk: docisk cos(fi) na połowie obwodu gniazda górnego (+x) i dolnego (-x)
        zs,roz=para; z_=np.sign(X[2]-zs); ra=np.hypot(X[0],X[1]); cf=np.maximum(z_*X[0]/ra,0); cosn=lambda x: np.stack([np.sign(x[2]-zs)*np.maximum(np.sign(x[2]-zs)*x[0]/np.hypot(x[0],x[1]),0),0*x[0],0*x[0]])
        gora=(cf*(z_>0)*dx).sum(); b=trak(cosn)*(M[1]/roz/gora)
    D=ib.get_dofs(fz).all(); 
    Kc,bc,_,I=condense(K,b,D=D); d=Kc.diagonal(); from scipy.sparse import diags
    import pyamg      # wielosiatka z ruchami sztywnymi jako jądrem: kilkadziesiąt iteracji zamiast tysięcy
    xyz=ib.doflocs; kier=np.zeros(K.shape[0],int)
    for i in range(3): kier[np.r_[ib.nodal_dofs[i],ib.edge_dofs[i]]]=i
    N=K.shape[0]; RB=np.zeros((N,6))
    for i in range(3):
        k=kier==i; RB[k,i]=1; e=np.eye(3)[i]
        for j in range(3): RB[k,3+j]=(np.cross(np.eye(3)[j],xyz[:,k].T)@e)/100
    ml=pyamg.smoothed_aggregation_solver(Kc.tocsr(),B=RB[I],strength=('symmetric',{'theta':0.02}),max_coarse=500)
    x,info=cg(Kc,bc,rtol=1e-7,maxiter=2000,M=ml.aspreconditioner()); u=np.zeros(K.shape[0]); u[I]=x
    # obrót sztywny obszaru obciążenia (najmniejsze kwadraty)
    U=fb.interpolate(u).value; kat=None
    if para: g_=z_>0; kat=float((np.average(U[0][g_],weights=(cf*dx)[g_])-np.average(U[0][~g_],weights=(cf*dx)[~g_]))/roz)
    w=np.sqrt(dx).ravel(); r=(X-c0).reshape(3,-1); U=U.reshape(3,-1); Z=np.zeros(r.shape[1]); O=np.ones(r.shape[1])
    R=np.vstack([np.c_[O,Z,Z,Z,r[2],-r[1]]*w[:,None],np.c_[Z,O,Z,-r[2],Z,r[0]]*w[:,None],np.c_[Z,Z,O,r[1],-r[0],Z]*w[:,None]]); s=np.linalg.lstsq(R,(U*w).ravel(),rcond=None)[0]
    # von Mises w środkach elementów, percentyl 99.5 poza osobliwościami
    g=ib.interpolate(u).grad; e=(g+g.transpose(1,0,2,3))/2; tr=e[0,0]+e[1,1]+e[2,2]; S=2*mu*e; 
    for i in range(3): S[i,i]+=la*tr
    vm=np.sqrt(((S[0,0]-S[1,1])**2+(S[1,1]-S[2,2])**2+(S[2,2]-S[0,0])**2)/2+3*(S[0,1]**2+S[1,2]**2+S[0,2]**2)).max(1)
    return dict(kat=kat,tet=m.nelements,dof=K.shape[0],umax=float(np.abs(u.reshape(-1,3) if False else np.sqrt(sum(u[ib.nodal_dofs[i]]**2 for i in range(3)))).max()),obrot=s[3:].tolist(),przes=s[:3].tolist(),vm995=float(np.percentile(vm,99.5)),vm_max=float(vm.max()),zb=info,bb=[round(v,1) for v in bb])
near=lambda x,y,cx,cy,r,t=.6: abs(np.hypot(x-cx,y-cy)-r)<t
SR=[(x,z) for x in(-29,29,54) for z in(10,30)]
def otw(x,z,L,r=2.65): 
    k=np.zeros(x.shape,bool)
    for a,b in L: k|=near(x,z,a,b,r,.45)
    return k
D=1.25; F1,M1=94.3,49500.; F2,M2=68.7,23800.; FX=303.
SB=[(-185,-12),(-166,-12),(-185,48),(-166,48),(-92,-8),(-92,48)]
P50=[(a*17.68,b*17.68) for a in(-1,1) for b in(-1,1)]
def przyp(d):
    f=lambda n:f'{d}/{n}.step'
    kol=lambda x,y,z: ((x<-155.5)&(x>-195)&(otw(y,z,[(a,b) for a in(-155,-95) for b in(18,72)],2.75)))|((y>-84.5)&(y<-67.5)&otw(x,z,[(a,b) for a in(-140,-120) for b in(18,72)],2.75))
    Q={
    'nasada_1':(f('nasada_1'),6,EP,lambda x,y,z:near(x,y,0,0,15.05),lambda x,y,z:(abs(y)<25.5)&otw(x,z,SR),F1,M1,(0,0,20)),
    'korpus_j1':(f('korpus_j1'),8,EP,lambda x,y,z:(x<-66.9),lambda x,y,z:near(x,y,0,0,21.02,.5)&((z>16)|(z<-43)),F1,M1,(0,0,-13)),
    'siodlo_g':(f('siodlo_g'),11,EP,lambda x,y,z:(z<.1),kol,FX,61800.,(-135,-125,45)),
    'plyta_g':(f('plyta_g'),12,EA,lambda x,y,z:otw(x,y,[(a,b) for a in(-248,-222,-48,-22) for b in(17,43)],2.25)&(z>.2)&(z<9.8),lambda x,y,z:otw(x,y,SB,3.25),FX,61800.,(-137,17,5)),
    'koncowka_1':(f('koncowka_1'),6,EP,lambda x,y,z:(abs(y)<25.5)&otw(-x,z,SR),lambda x,y,z:near(x,y,0,0,21.02,.5)&((z<7)|(z>33)),F2,M2,(0,0,20)),
    'koncowka_2':(f('koncowka_2'),7,EP,lambda x,y,z:(abs(y)<25.5)&otw(-x,z,SR),lambda x,y,z:near(x,y,0,0,16.02,.5)&((z<7)|(z>33)),47.,5600.,(0,0,20)),
    'korpus':(f('korpus'),8,EP,lambda x,y,z:near(x,z,-35,17,6.02,.4),lambda x,y,z:(abs(y)<20.3)&((abs(z+33.85)<.05)|(abs(z+54.15)<.05)),35.,6650.,(-13,0,-44)),
    'widelki':(f('widelki'),8,EP,lambda x,y,z:otw(x,y,P50,4.0)&(z>34.2),lambda x,y,z:(abs(y)>36)&otw(x,z,[(a,39) for a in(-42,-5,26)],3.2),47.,5600.,(-7,0,39)),
    'kolnierz':(f('kolnierz'),5,EP,lambda x,y,z:near(x,y,0,0,10.05),lambda x,y,z:otw(x,y,P50,3.3)&(z<9.9),47.,5600.,(0,0,5)),
    'plyta_z':(f('plyta_z'),12,EA,lambda x,y,z:otw(y,z,[(a,b) for a in(12,38) for b in(-73,-47,27,53)],2.25),lambda x,y,z:otw(y,z,[(-13,-78),(-13,-10),(-13,13),(64,-78),(64,-10),(64,13)],2.1),111.,49000.,(-72,25,-30)),
    }
    return Q
def zad(a):
    n,(fn,h,E,z,o,F,M,c)=a
    r1=licz(fn,h,E,z,o,[0,0,-F],[0,M,0],c); r2=licz(fn,h,E,z,o,[0,0,0],[M,0,0],c)
    P={'korpus_j1':(-13,66),'koncowka_1':(20,33),'koncowka_2':(20,33)}.get(n)
    if P: r3=licz(fn,h,E,z,o,[0,0,0],[0,M,0],c,para=P); return n,dict(r1,cy=r3['kat']/M,cy_blok=r1['obrot'][1]/M,cx=r2['obrot'][0]/M,E=E,M=M,umax=r3['umax'])
    return n,dict(r1,cy=r1['obrot'][1]/M,cx=r2['obrot'][0]/M,M=M)
if __name__=='__main__':
    Q=przyp(sys.argv[1]); os.environ['OMP_NUM_THREADS']='1'
    it=[(k,v) for k,v in Q.items() if len(sys.argv)<3 or k in sys.argv[2:]]; R={}
    for a in it:
        n,r=zad(a); R[n]=r
        print(f"{n:11s} tet={r['tet']:6d} dof={r['dof']:6d} umax={r['umax']:.3f} mm  cy={r['cy']:.2e} cx={r['cx']:.2e} rad/Nmm  vM(99.5%)={r['vm995']:.1f} max={r['vm_max']:.1f} MPa zb={r['zb']} bb={r['bb']}",flush=True)
        json.dump(r,open(f'{sys.argv[1]}/{n}.json','w'))
        k=os.path.dirname(os.path.abspath(__file__))+'/podatnosci.json'; W=json.load(open(k)) if os.path.exists(k) else {}; W[n]={o:float(f'{r[o]:.3g}') for o in('cy','cx')}; json.dump(W,open(k,'w'),indent=1)   # czyta to ugiecia.py
