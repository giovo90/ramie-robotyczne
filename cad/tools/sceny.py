#!/usr/bin/env python3
"""Zapisuje zakładkę Try it: pełny cykl wymiany arkusza i przejazd +-400 mm z tych samych trajektorii co kontrola kolizji."""
import json,sys
from cykl import *
# Granice sił są z zapasem: scena trwa najwyżej 30 s, więc ruch bywa kilka razy szybszy niż na maszynie
N={'os_x':'1500 N','os_z':'800 N','j1':'60 N·m','j2':'40 N·m','j3':'20 N·m','posuw':'180 N','pochylenie':'60 N·m','szczeki':'20 N·m','plyta':'20 N·m','d_x1':'20 N·m','d_h2d':'20 N·m'}
TOL={'os_x':1.5,'os_z':1.2,'posuw':2,'j1':.5,'j2':.5,'j3':.5,'pochylenie':.4,'plyta':.4,'szczeki':.4,'d_x1':.6,'d_h2d':.6}
def uprosc(P,tol):
    """Douglas i Peucker na przebiegu (czas, położenie), odchyłka liczona w osi położenia"""
    if len(P)<3: return P
    (t0,a),(t1,b)=P[0],P[-1]; e=[abs(v-(a+(b-a)*(t-t0)/(t1-t0))) for t,v in P[1:-1]]; i=max(range(len(e)),key=e.__getitem__)
    return [P[0],P[-1]] if e[i]<=tol else uprosc(P[:i+2],tol)[:-1]+uprosc(P[i+1:],tol)
def kroki(lst,t0=0.3):
    """Ruchy osi jako odcinki czasu, uproszczone do limitu 100 kroków na scenę, i opis kroków cyklu"""
    f=lambda s:q(s) if 'phi' in s else s; t=t0; op=[]; sk=min(1,28.5/sum(s[2]+.15*(s[2]>.6) for s in lst[1:])); lst=[(a,b,dt*sk,*c) for a,b,dt,*c in lst]   # scena ma limit 30 s
    S={j:[(0,v),(t0,v)] for j,v in f(lst[0][1]).items()}
    for nb,b,dt,co in lst[1:]:
        qb=f(b); op.append(dict(nazwa=nb,t=t,dt=dt,co=co)); t+=dt
        for j in S: S[j].append((t,qb[j]))
        if dt>.6:
            t+=.15
            for j in S: S[j].append((t,qb[j]))
    for m in (1,1.5,2,3,4,6):
        d=[]
        for j,p in S.items():
            u=uprosc(p,TOL[j]*m); d.append({'t':0,'for':0.2,'drive':j,'to':round(p[0][1],2),'most':N[j]})
            for (ta,a),(tb,b) in zip(u,u[1:]):
                if abs(b-a)>1e-3: d.append(dict(t=round(ta,2),**{'for':round(tb-ta,2)},drive=j,to=round(b,2),most=N[j]))
        if len(d)<=86: break
    print('kroków',len(d),'tolerancja ×',m)
    for j in S:
        r=sorted([x for x in d if x['drive']==j],key=lambda x:x['t'])
        for a,b in zip(r,r[1:]): a['hold']=round(max(0,b['t']-a['t']-a['for']),2)
        r[-1]['hold']=999
    return d,op,t
def ark(st,druk):
    """Płyta z zaczepem stojąca w stacji, jako rekwizyt"""
    s=[{'box':[254,241,0.6],'at':[0,120.5,0.3]},{'box':[160,33,1],'at':[0,-5.5,1]}]
    if druk: s+=[{'cylinder':[75,16],'at':[0,125,8.6]},{'cylinder':[40,55],'at':[0,125,28]}]
    for a in s: a['ghost']=True   # przechwytuje ją model płyty w szczękach
    return dict(at=[st['x'],st['y'],st['T']],shapes=s,material='1018 steel',color='#8d8a80',fixed=True)
def scena(tytul,lst,props,widok0):
    """widok0: co widać na początku; przekazanie arkusza robią zmiany przezroczystości"""
    st=q(lst[0][1]); dr,op,T=kroki(lst); ch=[]
    def zm(t,n,o): ch.append(dict(t=round(t,2),**{'for':0.05},change=n,opacity=o))
    R=['arkusz_r','zaczep_r']; W=['wydruk_r']; SR=['arkusz_r1','zaczep_r1']
    wid=lst[0][3]   # płyta w szczękach od początku sceny
    for n in R+W: zm(0,n,int(wid=='brudny' or wid=='czysty' and n in R))
    if wid=='czysty': [zm(0,n,0) for n in SR]
    stan=wid
    for o in op:
        if o['co']!=stan:
            if o['co']=='brudny': [zm(o['t'],n,1) for n in R+W]; zm(o['t'],'z_drukarki',0)
            elif stan=='brudny': [zm(o['t'],n,0) for n in R+W]; zm(o['t'],'na_polce',1)
            elif o['co']=='czysty': [zm(o['t'],n,1) for n in R]; [zm(o['t'],n,0) for n in SR]
            elif stan=='czysty': [zm(o['t'],n,0) for n in R]; zm(o['t'],'nowy',1)
            stan=o['co']
    kon=q(lst[-1][1])
    return {'title':tytul,'seconds':round(T+1),'expect':[],'inputs':['main.l1 = 320 mm','main.l2 = 320 mm','main.h_blatu = 890 mm'],
       'joints':{j:{'start':round(v,2)} for j,v in st.items()},'props':props,'steps':sorted(dr+ch,key=lambda s:s['t'])}
def main(kat):
    c=wymiana('mk4_2','polka_1','regal',1); i=[j for j,s in enumerate(c) if 'regał' in s[0]][0]; h=[j for j,s in enumerate(c) if 'Cofnięcie do' in s[0]]; m,po=STACJE['mk4_2'],STACJE['polka_1']
    p=przejazd400(100); s2=q(p[0][1]); d2,_,T2=kroki(p)
    tab={'title':'Try it','show':'world','format':'3.154','physics':8,'result':'simulated','place':'garage','floor':{'z':0},'scaleProp':False,
     'design':{'fixed':True,'flexible':['all'],'standIns':{}},
     'camera':{'from':[20,24],'at':['plyta_z',-250,150,0],'span':2000},
     'scenes':[
      scena('Zdjęcie płyty z MK4',c[:h[0]+1],{'z_drukarki':ark(m,True)},0),
      scena('Odłożenie na półkę',c[h[0]:i],{'na_polce':dict(ark(po,True),opacity=0)},0),
      scena('Czysta płyta z regału do MK4',c[i-1:],{'na_polce':ark(po,True),'nowy':dict(ark(m,False),opacity=0)},0),
      scena('Otwarcie drzwi X1',drzwi('x1'),{},0),
      {'title':'Przejazd 400 mm','seconds':round(T2+1),'expect':[],'inputs':['main.l1 = 320 mm','main.l2 = 320 mm','main.h_blatu = 890 mm'],
       'camera':{'from':[-25,12],'at':[300,0,900],'span':1900},'joints':{j:{'start':round(v,2)} for j,v in s2.items()},'steps':d2}]}
    for s in tab['scenes']:
        for x in s['steps'][:1]: x['button']='Start'
    json.dump(tab,open(kat+'/try_it.tab.txt','w'),ensure_ascii=False,indent=1)
main(sys.argv[1])
