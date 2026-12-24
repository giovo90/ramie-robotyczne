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
    NIES=['arkusz_r','stopka_r','nakladka_r','wydruk_r']
    lan={'j3':['j3','posuw'],'j2':['j2','j3','posuw'],'j1':['j1','j2','j3','posuw'],'os_z':['os_z','j1','j2','j3','posuw'],'os_x':OSIE}
    M_PL=1.39        # wydruk 1 kg + arkusz 0,39 kg (do zważenia)
    poz={'stacja (przegub 150/23,5)':q(S(0,978,wy=WY)),'przejazd':q(S(0,986)),'przed krawędzią':dict(os_x=0,os_z=0,**dict(zip(('j1','j2','j3'),ik(600,-165,0))),posuw=IN),'pełny wysięg':dict(os_x=0,os_z=226,j1=90,j2=0,j3=0,posuw=IN)}
    out={}
    for n,q_ in poz.items():
        T=r.T(q_); print('\n==',n)
        ark=T['posuw']@r.M0['arkusz_r']; pl=(ark[:3,:3]@np.array([120.5,0,30]))+ark[:3,3]
        for j,gr in lan.items():
            nm=[b for b in r.body if r.grupa[b] in gr and b not in NIES]
            m,c=st.grupa(nm,T); m2=m+M_PL; c2=(m*c+M_PL*pl)/m2
            os_=np.array(r.J[j]['axis'][0],float)
            i=OSIE.index(j); Tp=T[OSIE[i-1]] if i else np.eye(4); p=Tp[:3,:3]@os_+Tp[:3,3]
            if j=='os_x': p=np.array([-135.,30,874])+[q_['os_x'],0,0]
            if j=='os_z': p=Tp[:3,:3]@np.array([-1000-105,-85,0])+Tp[:3,3]
            d=c2-p; Mx,My=m2*g*d[1]/1000,m2*g*d[0]/1000
            print(f'  {j:5s} masa {m:5.2f} kg + ładunek {M_PL}, środek dx={d[0]:6.0f} dy={d[1]:6.0f} mm, moment {math.hypot(Mx,My):5.1f} Nm (Mx {Mx:.1f}, My {My:.1f})')
            out[n,j]=(m2,Mx,My)
