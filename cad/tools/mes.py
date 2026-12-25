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
def zespol(L):
    """Dwie połówki skręcone śrubami: dosunięte o szczelinę montażową i zespolone (docisk śrub jest większy niż siła rozwierająca)"""
    import cadquery as cq; a=None
    for f,d in L: b=cq.importers.importStep(f).translate(d); a=b if a is None else a.union(b,tol=.002,clean=True)
    o=L[0][0].replace('.step','_zespol.step'); cq.exporters.export(a,o); return o
def siatka(fn,h):
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); 
    gmsh.model.occ.importShapes(fn if isinstance(fn,str) else zespol(fn))
    gmsh.model.occ.synchronize()
    gmsh.option.setNumber('Mesh.MeshSizeMax',h); gmsh.option.setNumber('Mesh.MeshSizeMin',h/3); gmsh.option.setNumber('Mesh.MeshSizeFromCurvature',6); gmsh.option.setNumber('Mesh.Algorithm3D',10)
    try: gmsh.model.mesh.generate(3)
    except Exception: gmsh.model.mesh.clear(); gmsh.option.setNumber('Mesh.Algorithm3D',1); gmsh.option.setNumber('Mesh.MeshSizeMax',h*.9); gmsh.model.mesh.generate(3)
    t,c,_=gmsh.model.mesh.getNodes(); X=c.reshape(-1,3); _,_,en=gmsh.model.mesh.getElements(3); idx={int(a):i for i,a in enumerate(t)}
    T=np.array([idx[int(a)] for a in en[0]]).reshape(-1,4); u,inv=np.unique(T,return_inverse=True); bb=gmsh.model.getBoundingBox(-1,-1); gmsh.finalize()
    return MeshTet(X[u].T,inv.reshape(-1,4).T),bb
def licz(fn,h,E,zam,obc,F,M,c,nu=0.35,para=None,sworzen=None):
    """zam, obc: predykaty na środkach ścian (x,y,z); F [N], M [Nmm] względem punktu c. para: (z środka, rozstaw łożysk, oś poprzeczna 0=x 1=y).
    sworzen: ściany oparte na sworzniu, tylko docisk promieniowy, obrót wolny"""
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
    if sworzen:
        fs=FacetBasis(m,el,facets=bf[sworzen(*mid)],intorder=4); K=K+BilinearForm(lambda u,v,w: 3e3*dot(u,w.n)*dot(v,w.n)).assemble(fs)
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
    if para:   # moment jako para sił łożysk: docisk cos(fi) na połowie obwodu gniazda górnego (+) i dolnego (-)
        zs,roz,os_=para; z_=np.sign(X[2]-zs); ra=np.hypot(X[0],X[1]); cf=np.maximum(z_*X[os_]/ra,0)
        cosn=lambda x: np.stack([np.maximum(np.sign(x[2]-zs)*x[os_]/np.hypot(x[0],x[1]),0)*np.sign(x[2]-zs)*(k==os_) for k in range(3)])
        gora=(cf*(z_>0)*dx).sum(); b=trak(cosn)*((M[1] if os_==0 else M[0])/roz/gora)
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
    if para: g_=z_>0; kat=float((np.average(U[os_][g_],weights=(cf*dx)[g_])-np.average(U[os_][~g_],weights=(cf*dx)[~g_]))/roz)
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
D=1.25; F1,M1=109.9,57400.; F2,M2=80.8,28100.; F3,M3=55.8,10600.; FX=332.6      # masy.py: pełny ciężar z ładunkiem x 1.25
SB=[(185,-12),(166,-12),(185,48),(166,48),(92,-8),(92,48)]
P50=[(a*17.68,b*17.68) for a in(-1,1) for b in(-1,1)]
def przyp(d):
    f=lambda n:f'{d}/{n}.step'
    WX=lambda x,y,z:otw(x,y,[(a,b) for a in(222,248,22,48) for b in(17,43)],2.5)&(z>.2)&(z<4.8)
    def kol(h): return lambda x,y,z: ((x>155.4)&(x<195)&otw(y,z,[(a,b) for a in(-155,-95) for b in(18,h-18)],3.0))|((y<-66.9)&(y>-85)&otw(x,z,[(a,b) for a in(120,140) for b in(18,h-18)],3.0))
    SIL=lambda x,y,z:(y>20.05)&(y<25.95)&(((abs(z+41.3+15.5)<1.9)|(abs(z+41.3-15.5)<1.9))&((abs(abs(x+62)-15.5)<4.9)))
    Q={   # nazwa: (plik, siatka, materiał, zamocowanie, obciążenie, siła, moment, punkt[, dodatki])
    'nasada_1':(f('nasada_1'),6,EP,lambda x,y,z:near(x,y,0,0,15.05),lambda x,y,z:(abs(y)<25.5)&otw(x,z,SR),F1,M1,(0,0,20)),
    'korpus_j1':([(f('korpus_j1'),(0,0,0)),(f('pokrywa_j1'),(.2,0,0))],7,EP,lambda x,y,z:(x>66.9),lambda x,y,z:near(x,y,0,0,21.02,.5)&((z>13)|(z<-70)),F1,M1,(0,0,-28.5)),
    'siodlo_g':(f('siodlo_g'),10,EP,lambda x,y,z:(z<.1),kol(90),FX/2,61800./2,(130,-125,45)),
    'siodlo_d':(f('siodlo_d'),10,EP,lambda x,y,z:(z<.1),kol(90),FX/2,61800./2,(130,-125,45)),
    'plyta_g':(f('plyta_g'),6,EA,WX,lambda x,y,z:otw(x,y,SB,3.25)&(z>.2)&(z<4.8),FX/4,61800./4,(137,17,2.5)),
    'koncowka_1':([(f('koncowka_1l'),(0,0,0)),(f('koncowka_1p'),(0,.2,0))],6,EP,lambda x,y,z:(abs(y)<25.5)&otw(-x,z,SR),lambda x,y,z:near(x,y,0,0,21.02,.5)&((z<2)|(z>30)),F2,M2,(0,0,16)),
    'koncowka_2':([(f('koncowka_2l'),(0,0,0)),(f('koncowka_2p'),(0,.2,0))],6,EP,lambda x,y,z:(abs(y)<25.5)&otw(-x,z,SR),lambda x,y,z:near(x,y,0,0,16.02,.5)&((z<2)|(z>30)),F3,M3,(0,0,16)),
    'korpus':(f('korpus'),7,EP,SIL,lambda x,y,z:(abs(y)<20.3)&((abs(z+33.85)<.05)|(abs(z+54.15)<.05)),35.,7500.,(-13,0,-44),dict(sworzen=lambda x,y,z:near(x,z,-35,17,6.02,.4))),
    'widelki':(f('widelki'),7,EP,lambda x,y,z:otw(x,y,P50,4.0)&(z>34.2),lambda x,y,z:(abs(y)>36)&otw(x,z,[(a,39) for a in(-60,-15,26)],3.2),F3,M3,(-16,0,39)),
    'kolnierz':(f('kolnierz'),5,EP,lambda x,y,z:near(x,y,0,0,10.05),lambda x,y,z:otw(x,y,P50,3.3)&(z<15.9),F3,M3,(0,0,8)),
    'plyta_z':(f('plyta_z'),7,EA,lambda x,y,z:otw(y,z,[(a,b) for a in(12,38) for b in(-73,-47,27,53)],2.4),lambda x,y,z:otw(y,z,[(y,z) for y in(31,-31) for z in(14,-40,-82)],2.5),F1/2,M1/2,(74.5,0,-36)),
    }
    return Q
def zad(a):
    n,(fn,h,E,z,o,F,M,c,*dod)=a; dod=dod[0] if dod else {}
    P={'korpus_j1':(-28.5,90),'koncowka_1':(16,35),'koncowka_2':(16,35)}.get(n)
    r1=licz(fn,h,E,z,o,[0,0,-F],[0,M,0],c,**dod)
    if P:
        r2=licz(fn,h,E,z,o,[0,0,0],[M,0,0],c,para=(*P,1)); r3=licz(fn,h,E,z,o,[0,0,0],[0,M,0],c,para=(*P,0)); return n,dict(r1,cy=abs(r3['kat'])/M,cx=abs(r2['kat'])/M,M=M,umax=r3['umax'],vm995=max(r1['vm995'],r2['vm995'],r3['vm995']))
    r2=licz(fn,h,E,z,o,[0,0,0],[M,0,0],c,**dod)
    return n,dict(r1,cy=r1['obrot'][1]/M,cx=r2['obrot'][0]/M,M=M)
if __name__=='__main__':
    Q=przyp(sys.argv[1]); os.environ['OMP_NUM_THREADS']='1'
    it=[(k,v) for k,v in Q.items() if len(sys.argv)<3 or k in sys.argv[2:]]; R={}
    for a in it:
        n,r=zad(a); R[n]=r
        print(f"{n:11s} tet={r['tet']:6d} dof={r['dof']:6d} umax={r['umax']:.3f} mm  cy={r['cy']:.2e} cx={r['cx']:.2e} rad/Nmm  vM(99.5%)={r['vm995']:.1f} max={r['vm_max']:.1f} MPa zb={r['zb']} bb={r['bb']}",flush=True)
        json.dump(r,open(f'{sys.argv[1]}/{n}.json','w'))
        k=os.path.dirname(os.path.abspath(__file__))+'/podatnosci.json'; W=json.load(open(k)) if os.path.exists(k) else {}; W[n]={o:float(f'{r[o]:.3g}') for o in('cy','cx')}; json.dump(W,open(k,'w'),indent=1)   # czyta to ugiecia.py
