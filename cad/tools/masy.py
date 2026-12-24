#!/usr/bin/env python3
"""Masy i momenty w osiach z modelu 3D oraz bilans napędów i ugięć. Użycie: masy.py built.json main.asm.txt"""
import sys, math, json
from robot import *
from cykl import *
g=9.81
def com(P,I):
    a,b,c=P[I[:,0]],P[I[:,1]],P[I[:,2]]; v=np.einsum('ij,ij->i',a,np.cross(b,c))/6
    return ((a+b+c)/4*v[:,None]).sum(0)/v.sum()
class Stat:
    def __init__(s,r):
        s.r=r; s.c={n:com(*r.shape[r.body[n]]) for n in r.body}
    def grupa(s,nazwy,T):
        M=0;S=np.zeros(3)
        for n in nazwy:
            W=T[s.r.grupa[n]]@s.r.M0[n]; m=s.r.g[n]/1000; M+=m; S+=m*(W[:3,:3]@s.c[n]+W[:3,3])
        return M,S/M
if __name__=='__main__':
    r=Robot(sys.argv[1],sys.argv[2]); st=Stat(r)
    NIES=['arkusz_r','zaczep_r','wydruk_r']
    lan={**{j:OSIE[OSIE.index(j):] for j in('pochylenie','j3','j2','j1','os_z')},'os_x':OSIE}
    GL={'mk4':PLYTY['mk4'][1],'x1':PLYTY['x1'][1],'h2d':PLYTY['h2d'][1]}; ARK={'mk4':'arkusz_m1','x1':'arkusz_x1','h2d':'arkusz_h2d'}
    LAD={t:1.0+(r.g[n]+r.g['zaczep_r'])/1000 for t,n in ARK.items()}   # wydruk 1 kg + płyta + zaczep, płyty do zważenia
    M_PL=LAD['h2d']; print('Ładunek [kg]:',{k:round(v,2) for k,v in LAD.items()})
    poz={'chwytanie H2D, posuw 292':q(S(0,HB+300,u=OUT,wy=100)),'stacja H2D':q(S(0,STACJE['h2d']['T'],wy=wy(STACJE['h2d']))),'przejazd z płytą H2D':q(S(0,986,wx=PLYTY['h2d'][2],wy=PLYTY['h2d'][3])),'przed krawędzią':dict(os_x=0,os_z=0,**dict(zip(('j1','j2','j3'),ik(600,PASS['wy'],0))),posuw=IN),'pełny wysięg':dict(os_x=0,os_z=226,j1=90,j2=0,j3=0,posuw=IN)}
    out={}
    for n,q_ in poz.items():
        T=r.T(q_); print('\n==',n)
        ark=T['plyta']@r.M0['arkusz_r']; pl=(ark[:3,:3]@np.array([GL['h2d']/2,0,30]))+ark[:3,3]
        for j,gr in lan.items():
            nm=[b for b in r.body if r.grupa[b] in gr and b not in NIES]
            m,c=st.grupa(nm,T); m2=m+M_PL; c2=(m*c+M_PL*pl)/m2
            os_=np.array(r.J[j]['axis'][0],float)
            i=OSIE.index(j); Tp=T[OSIE[i-1]] if i else np.eye(4); p=Tp[:3,:3]@os_+Tp[:3,3]
            if j=='os_x': p=np.array([-135.,30,874])+[q_['os_x'],0,0]
            if j=='os_z': p=Tp[:3,:3]@np.array([r.M0['szyna_z'][0,3],-125,0])+Tp[:3,3]
            d=c2-p; Mx,My=m2*g*d[1]/1000,m2*g*d[0]/1000
            print(f'  {j:5s} masa {m:5.2f} kg + ładunek {M_PL:.2f}, środek dx={d[0]:6.0f} dy={d[1]:6.0f} mm, moment {math.hypot(Mx,My):5.1f} Nm (Mx {Mx:.1f}, My {My:.1f})')
            out[n,j]=(m2,Mx,My)
    for gr in OSIE: print(gr,round(sum(r.g[b] for b in r.body if r.grupa[b]==gr and b not in NIES)/1000,2),'kg', [round(float(v),1) for v in st.grupa([b for b in r.body if r.grupa[b]==gr and b not in NIES],{k:np.eye(4) for k in OSIE+['stale']})[1]-r.M0['plyta_g'][:3,3]])
