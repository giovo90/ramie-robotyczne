#!/usr/bin/env python3
"""Drugie, niezależne obliczenie przemieszczeń: przestrzenna rama prętowa metodą macierzy sztywności (6 stopni swobody w węźle).
Masy i środki mas prosto z siatek modelu, podatności wydruków z mes.py. ugiecia.py liczy to samo metodą obciążeń jednostkowych.
Zwraca też ruch każdej grupy robota, z którego korzysta kontrola kolizji przy ugięciu. Użycie: ramka.py built.json main.asm.txt"""
import sys,math,json,os
import numpy as np
from robot import *
from cykl import *
G=9.81; E=69000.; GG=26000.
MES=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/podatnosci.json'))
from ugiecia import PA,PS,PM,A as KA,IX as KIX,IY as KIY,KD,LOZ,KPAS,KB,CB
SZT=1e9
def obroc(R,k6):
    """Sztywność sprężyny z osi lokalnych R (kolumny) do układu globalnego"""
    Q=np.zeros((6,6)); Q[:3,:3]=R.T; Q[3:,3:]=R.T; return Q.T@np.diag(k6)@Q
def osie(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
class Rama:
    def __init__(s): s.X=[]; s.K=[]; s.F={}
    def w(s,p): s.X.append(np.array(p,float)); return len(s.X)-1
    def dodaj(s,i,j,k): s.K.append((i,j,k))
    def spr(s,i,j,k):
        """Sprężyna 6x6 między węzłami i, j (j=-1: ziemia)"""
        s.dodaj(i,j,np.block([[k,-k],[-k,k]]))
    def pret(s,i,j,A,Iy,Iz,J,z=(0,0,1)):
        """Pręt: Iy zgina w płaszczyźnie z osią z, Iz w bok"""
        d=s.X[j]-s.X[i]; L=np.linalg.norm(d); x=d/L; z=np.array(z,float); z-=z@x*x; z/=np.linalg.norm(z); y=np.cross(z,x); R=np.vstack([x,y,z])
        k=np.zeros((12,12)); a=E*A/L; t=GG*J/L
        for p,q,v in ((0,0,a),(0,6,-a),(6,6,a),(3,3,t),(3,9,-t),(9,9,t)): k[p,q]=k[q,p]=v
        for I,u,r,sg in ((Iz,1,5,1),(Iy,2,4,-1)):
            b=12*E*I/L**3; c=6*E*I/L**2*sg; e=4*E*I/L; f=2*E*I/L
            for p,q,v in ((u,u,b),(u,u+6,-b),(u+6,u+6,b),(u,r,c),(u,r+6,c),(u+6,r,-c),(u+6,r+6,-c),(r,r,e),(r+6,r+6,e),(r,r+6,f)): k[p,q]=k[q,p]=v
        Q=np.kron(np.eye(4),R); s.dodaj(i,j,Q.T@k@Q)
    def szt(s,i,j):
        """Sztywne połączenie: równanie kary na ruch bryły"""
        r=s.X[j]-s.X[i]; B=np.zeros((6,12)); B[:,:6]=np.eye(6); B[:,6:]=-np.eye(6); B[:3,3:6]=-np.array([[0,-r[2],r[1]],[r[2],0,-r[0]],[-r[1],r[0],0]]); s.dodaj(i,j,B.T@np.diag([SZT/100]*3+[SZT*100]*3)@B)
    def sila(s,i,F,p):
        """Siła F w punkcie p połączonym sztywno z węzłem i"""
        F=np.array(F,float); f=s.F.setdefault(i,np.zeros(6)); f[:3]+=F; f[3:]+=np.cross(np.array(p)-s.X[i],F)
    def licz(s):
        n=len(s.X)*6; K=np.zeros((n,n)); f=np.zeros(n)
        for i,j,k in s.K:
            I=np.arange(6*i,6*i+6)
            if j<0: K[np.ix_(I,I)]+=k[:6,:6]; continue
            I=np.r_[I,np.arange(6*j,6*j+6)]; K[np.ix_(I,I)]+=k
        for i,v in s.F.items(): f[6*i:6*i+6]+=v
        u=np.linalg.solve(K,f); assert np.abs(K@u-f).max()<1e-3; return u.reshape(-1,6)
KS=1.5e5      # N/mm: sztywność promieniowa wózka HGH15 (rząd wielkości z katalogów, dwa razy ostrożniej)
class Model:
    def __init__(s,built,asm):
        s.r=Robot(built,asm); r=s.r; s.c={}
        for n in r.body:
            P,I=r.shape[r.body[n]]; a,b,c=P[I[:,0]],P[I[:,1]],P[I[:,2]]; v=np.einsum('ij,ij->i',a,np.cross(b,c))/6; s.c[n]=((a+b+c)/4*v[:,None]).sum(0)/v.sum()
        N=('arkusz_r','zaczep_r','wydruk_r'); s.masy={}
        for g in OSIE:                         # masa i środek grupy w położeniu z modelu
            L=[n for n in r.body if r.grupa[n]==g and n not in N]; m=np.array([r.g[n]/1000 for n in L]); X=np.array([r.M0[n][:3,:3]@s.c[n]+r.M0[n][:3,3] for n in L]); s.masy[g]=(m.sum(),(m[:,None]*X).sum(0)/m.sum())
    def licz(s,q,lad=1.48,gl=320.,mn=1.,kd=KD,klad=1.,tylko=False,zryw=0.):
        """q: położenie osi; lad: masa ładunku [kg]; mn: mnożnik dynamiczny ładunku; zryw: siła odrywania przodu płyty na szczękach [N]; kd: pełzanie wydruków; klad: pełzanie przy ładunku.
        Zwraca węzły i przemieszczenia od ciężaru własnego (kd) i od ładunku (klad), z rozdzieleniem"""
        T=s.r.T(q); wyn=0
        for F_,k_ in (('wlasny',kd),('ladunek',klad)):
            if F_=='wlasny' and tylko: continue
            u,X,W=s._raz(q,T,lad*mn if F_=='ladunek' else 0,F_=='wlasny',gl,k_,zryw if F_=='ladunek' else 0); wyn=wyn+u
        return wyn,X,W
    def _raz(s,q,T,lad,wlasny,gl,kd,zryw=0.):
        r=s.r; R=Rama(); ox=q['os_x']; zt=ZR+q['os_z']; zb=HB+28; m=MES
        k6=lambda rx,ry,rz=1e-10,t=1e-8: [1/t]*3+[1/rx,1/ry,1/rz]     # podatności -> sztywności
        # blat i siodła: górne i dolne, kolumna przechodzi przez oba
        bl=R.w((ox+135,30,ZR)); R.spr(bl,-1,np.diag([1e7,1e7,1/KB,1/CB,1/5e-10,1e12]))
        wez={}; zc=zt-10.; ks={}
        zs={'g':zb+55,'d':zb-143}
        for n,z in zs.items():
            a=R.w((ox+137,17,z)); R.szt(bl,a) ; b=R.w((ox+130,-125,z)); c=R.w(R.X[b])
            R.szt(a,c); cs='siodlo_'+n; ry=kd*m[cs]['cy']+m['plyta_g']['cy']/2; rx=kd*m[cs]['cx']+m['plyta_g']['cx']/2; h=60.**2
            R.spr(c,b,np.diag([1/(kd*m[cs]['cy']*h),1/(kd*m[cs]['cx']*h),1e5,1/rx,1/ry,1e10])); ks[z]=b
        # kolumna
        ko=sorted({**ks,zc:None}.items()); wz=[]
        for z,b in ko:
            if b is None: b=R.w((ox+130,-125,z)) ; kz=b
            wz.append(b)
        for a,b in zip(wz,wz[1:]): R.pret(a,b,KA,KIY,KIX,5e4,z=(1,0,0))
        # wózki Z, płyta Z, korpus J1
        z1=R.w((ox+72,-125,zc)); z0=R.w(R.X[z1]); R.szt(kz,z0); cr=1/(2*KS*50**2)+1e-8; pz=m['plyta_z']
        R.spr(z0,z1,np.diag([4*KS/2,4*KS/2,1e6,1/(cr+pz['cx']/2),1/(cr+pz['cy']/2),1/3e-8]))
        P=lambda j,p: (T[OSIE[OSIE.index(j)-1]]@np.r_[p,1])[:3]
        O1,O2,O3=(P(j,r.J[j]['axis'][0]) for j in('j1','j2','j3')); a1,a2=math.radians(q['j1']),math.radians(q['j1']+q['j2']); a3=a2+math.radians(q['j3'])
        O1=np.array([O1[0],O1[1],zt-15]); O2=np.array([O2[0],O2[1],zt+67]); O3=np.array([O3[0],O3[1],zt+80])
        def przegub(p,na,loz,I,Lw,cz):
            """cz: lista (część, kąt osi, mnożnik pełzania)"""
            i=R.w(p); j=R.w(p); C=np.eye(3)*0
            c=2/(LOZ*loz**2)+Lw/(E*I); C=np.diag([c,c,1e-9])
            for n,a in cz: Q=osie(a); C=C+Q@np.diag([kd*m[n]['cx'],kd*m[n]['cy'],0])@Q.T
            k=np.zeros((6,6)); k[:3,:3]=np.eye(3)*1e6; k[3:,3:]=np.linalg.inv(C); R.spr(i,j,k); R.szt(na,i); return j
        j1=przegub(O1,z1,90,31900,85,[('korpus_j1',0),('nasada_1',a1)])
        def ramie(j,A,B,a,z):
            e=np.array([math.cos(a),math.sin(a),0]); n=np.array([-e[1],e[0],0]); k=[]
            for s_ in(-36,36):
                p=np.array([A[0],A[1],z])+n*s_; x,y,w=R.w(p+18*e),R.w(p+160*e),R.w(p+302*e); R.szt(j,x); R.pret(x,y,PA,PM,PS,2000); R.pret(y,w,PA,PM,PS,2000); k.append(w)
            c=R.w((B[0],B[1],z)); 
            for w in k: R.szt(c,w)
            return c
        k1=ramie(j1,O1,O2,a1,zt+67)
        j2=przegub(O2,k1,35,31900,62,[('koncowka_1',a1),('nasada_1',a2)]); k2=ramie(j2,O2,O3,a2,zt+131)
        j3=przegub(O3,k2,35,5968,52,[('koncowka_2',a2),('kolnierz',a3),('widelki',a3)])
        # chwytak: oś pochylenia, prostowanie trzyma pas posuwu albo śruby 15 stopni
        e=np.array([math.cos(a3),math.sin(a3),0]); po=np.array([O3[0],O3[1],zt+17])-35*e; i=R.w(po); t=R.w(po); R.szt(j3,i)
        cp=kd*m['korpus']['cy']+(1/(KPAS*65**2) if q['pochylenie']<14.9 else 1/(2*2000*51**2)); Q=osie(a3); k=np.zeros((6,6)); k[:3,:3]=np.eye(3)*1e5; k[3:,3:]=Q@np.diag([1/(kd*m['korpus']['cx']),1/cp,1e9])@Q.T; R.spr(i,t,k)
        W=dict(os_x=ks[zb+55],os_z=z1,j1=j1,j2=j2,j3=j3,pochylenie=t,posuw=t,szczeki=t,plyta=t)
        if wlasny:
            for g,(M,c) in s.masy.items(): R.sila(W[g],[0,0,-M*G],(T[g]@np.r_[c,1])[:3])
        pl=T['plyta']@r.M0['arkusz_r']; s.pl=(pl@np.array([gl/2,0,.5,1]))[:3]
        s.szcz=(T['posuw']@r.M0['szczeka_d']@np.array([21.5,0,.5,1]))[:3]
        if lad: R.sila(t,[0,0,-lad*G],s.pl)
        if zryw: R.sila(t,[0,0,-zryw],s.szcz)
        return R.licz(),R.X,W
    def ruch(s,u,X,W):
        """Macierze małego ruchu sztywnego każdej grupy"""
        D={}
        for g,i in W.items():
            f=u[i,3:]; a=np.linalg.norm(f); M=np.eye(4)
            if a>1e-12: M[:3,:3]=rot(f/a,math.degrees(a))
            M[:3,3]=X[i]+u[i,:3]-M[:3,:3]@X[i]; D[g]=M
        return D
    def punkt(s,u,X,W,g,p): D=s.ruch(u,X,W)[g]; return (D@np.r_[p,1])[:3]-p
def pozycje():
    h=STACJE['h2d']; P=PLYTY['h2d']
    return {'H2D, płyta na tacy w komorze':q(S(0,h['T']+40,wy=wy(h),u=IN)),'przejazd z płytą H2D':q(S(0,986,wx=P[2],wy=P[3])),'przed krawędzią, +400':q(S(0,ZR+400,**PASS)),'przed krawędzią, -400':q(S(0,ZR-400,**PASS)),'pełny wysięg w głąb, +226':{**q(S(0,ZR+226,wx=0,wy=J1Y+639.9,phi=90))}}
if __name__=='__main__':
    M=Model(*sys.argv[1:3]); print({k:(round(float(v[0]),2)) for k,v in M.masy.items()})
    from ugiecia import ugiecie
    print('Opad środka płyty H2D [mm]: rama 3D / obciążenia jednostkowe')
    for n,q_ in pozycje().items():
        a=[]
        for lad,kw in ((0,{}),(1.48,dict(tylko=True))):
            u,X,W=M.licz(q_,lad,**kw); a.append(-M.punkt(u,X,W,'plyta',M.pl)[2])
        u,X,W=M.licz(q_,1.48); D=M.ruch(u,X,W)['plyta'][:3,:3]; po=math.degrees(math.acos(min(1,D[2,2])))
        b=ugiecie(0,q_['j1'],q_['j2'],q_['j3'],q_['os_z']),ugiecie(1.48,q_['j1'],q_['j2'],q_['j3'],q_['os_z'],wlasny=False)
        print(f'{n}: ciężar własny {a[0]:.1f} / {b[0]:.1f}, ładunek 1,48 kg {a[1]:.1f} / {b[1]:.1f}, razem {sum(a):.1f} / {sum(b):.1f}, pochylenie płyty {po:.2f} stopnia')
