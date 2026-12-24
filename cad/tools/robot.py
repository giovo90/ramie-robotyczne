"""Kinematyka i kontrola kolizji 3D na siatkach wyeksportowanych z modelu (cad --built built.json)."""
import json,re,base64,math,sys
import numpy as np, fcl
from zloz import *
OSIE=['os_x','os_z','j1','j2','j3','pochylenie','posuw','szczeki']   # łańcuch robota
DRZWI_O=['d_x1','d_h2d']                                # osobne zawiasy
PL='plyta'                                              # płyta w szczękach, jedzie z posuwem
def rot(axis,deg):
    a=np.array(axis,float); c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg)); x,y,z=a
    R=np.array([[c+x*x*(1-c),x*y*(1-c)-z*s,x*z*(1-c)+y*s],[y*x*(1-c)+z*s,c+y*y*(1-c),y*z*(1-c)-x*s],[z*x*(1-c)-y*s,z*y*(1-c)+x*s,c+z*z*(1-c)]])
    return R
class Robot:
    def __init__(s,built,asm):
        d=json.load(open(built)); t=open(asm).read()
        s.par={}; s.jp={}
        for m in re.finditer(r'joint (\w+) = (\w+)\((\w+)(?:\.\w+)?, (\w+)\.\w+',t):
            j,k,a,b=m.groups(); s.par[b]=a
            if k!='fixed': s.jp[b]=j
        s.J={j['name']:j for j in d['joints']}; s.q0={k:v['value'] for k,v in s.J.items()}
        s.shape={}; s.col={}; s.M0={}; s.files={}; s.g={}
        for k,sh in d['shapes'].items():
            P=np.frombuffer(base64.b64decode(sh['positions']),'<f4').reshape(-1,3).astype(float)
            I=sh.get('indices'); I=np.frombuffer(base64.b64decode(I),'<u4' if len(base64.b64decode(I))//4*4==len(base64.b64decode(I)) else '<u2').reshape(-1,3)
            s.shape[k]=(P,I)
        for b in d['bodies']:
            n=b['id'].split('#')[1]; s.M0[n]=np.array(b['matrix'],float).reshape(4,4).T; s.files[n]=b['file']; s.col[n]=b['color']; s.g[n]=b['grams']
        s.body={b['id'].split('#')[1]:b['shape'] for b in d['bodies']}
        s.grupa={n:s._gr(n) for n in s.body}
        s.obj={}
    def _gr(s,n):
        while n in s.par:
            if n in s.jp: return s.jp[n]
            n=s.par[n]
        return 'stale'
    def T(s,q):
        """Macierze ruchu grup względem pozycji z modelu"""
        out={'stale':np.eye(4)}; A=np.eye(4)
        for j in OSIE+[PL]+DRZWI_O:
            J=s.J[j]; p=np.array(J['axis'][0],float); a=np.array(J['axis'][1],float); dq=q.get(j,0.)-s.q0[j]; D=np.eye(4)
            if J['slides']: D[:3,3]=a*dq
            else:
                R=rot(a,dq); D[:3,:3]=R; D[:3,3]=p-R@p
            if j in DRZWI_O: out[j]=D
            elif j==PL: out[j]=out['posuw']@D
            else: A=A@D; out[j]=A.copy()
        return out
    def fcl(s,n):
        if n not in s.obj:
            P,I=s.shape[s.body[n]]; m=fcl.BVHModel(); m.beginModel(len(P),len(I)); m.addSubModel(P,I); m.endModel(); s.obj[n]=fcl.CollisionObject(m)
        return s.obj[n]
    def place(s,n,M):
        W=M@s.M0[n]; s.fcl(n).setTransform(fcl.Transform(W[:3,:3],W[:3,3])); return W
    def bb(s,n,M):
        W=M@s.M0[n]; P=s.shape[s.body[n]][0]; lo,hi=P.min(0),P.max(0)
        C=np.array([[x,y,z] for x in (lo[0],hi[0]) for y in (lo[1],hi[1]) for z in (lo[2],hi[2])])@W[:3,:3].T+W[:3,3]
        return C.min(0),C.max(0)
