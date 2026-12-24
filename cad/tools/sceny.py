#!/usr/bin/env python3
"""Zapisuje zakładkę Try it: pełny cykl wymiany arkusza i przejazd +-400 mm z tych samych trajektorii co kontrola kolizji."""
import json,sys
from cykl import *
N={'os_x':'400 N','os_z':'800 N','j1':'60 N·m','j2':'40 N·m','j3':'20 N·m','posuw':'120 N'}
def kroki(lst,t0=0.3):
    out=[]; t=t0; f=lambda s:q(s) if 'phi' in s else s; znacz={}
    for (na,a,*_),(nb,b,dt,co) in zip(lst,lst[1:]):
        qa,qb=f(a),f(b); znacz[nb+str(len(out))]=t
        for j in qb:
            if abs(qb[j]-qa[j])>1e-3: out.append(dict(t=round(t,2),**{'for':dt},drive=j,to=round(qb[j],2),most=N[j],hold=999))
        yield_=dict(nazwa=nb,t=t,dt=dt,co=co); out.append(yield_); t+=dt+0.15
    return out,t
def rozdziel(k,st):
    """Każda oś trzyma położenie do chwili następnego ruchu, od początku sceny"""
    d=[{'t':0,'for':0.2,'drive':j,'to':round(v,2),'most':N[j]} for j,v in st.items()]+[x for x in k if 'drive' in x]
    for j in st:
        r=sorted([x for x in d if x['drive']==j],key=lambda x:x['t'])
        for a,b in zip(r,r[1:]): a['hold']=round(b['t']-a['t']-a['for'],2)
        r[-1]['hold']=999
    return d,[x for x in k if 'nazwa' in x]
X0=DRUK[2]
def ark(x,z,druk): 
    s=[{'box':[254,241,0.6],'at':[0,120.5,0.3]},{'box':[140,25,14],'at':[0,-12.7,-7]}]
    if druk: s+=[{'cylinder':[75,16],'at':[0,125,8.6]},{'cylinder':[40,55],'at':[0,125,28]}]
    for a in s: a['ghost']=True   # kołki wchodzą w otwory stopki, których uproszczona bryła nie ma
    return dict(at=[x,345,z],shapes=s,material='1018 steel',color='#8d8a80',fixed=True)
def scena(tytul,lst,props,widok0):
    """widok0: co widać na początku; przekazanie arkusza robią zmiany przezroczystości"""
    st=q(lst[0][1]); k,T=kroki(lst); dr,op=rozdziel(k,st); ch=[]
    def zm(t,n,o): ch.append(dict(t=round(t,2),**{'for':0.05},change=n,opacity=o))
    R=['arkusz_r','stopka_r','nakladka_r']; W=['wydruk_r']; SR=['arkusz_r1','stopka_r1','nakladka_r1']
    for n in R+W: zm(0,n,0)
    stan=None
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
    c=cykl(2,0,1); i=[j for j,s in enumerate(c) if 'regał' in s[0]][0]
    p=przejazd400(100); s2=p[0][1]; k2,T2=kroki(p); d2,_=rozdziel(k2,s2)
    tab={'title':'Try it','show':'world','format':'3.154','physics':8,'result':'simulated','place':'garage','scaleProp':False,
     'design':{'fixed':True,'flexible':['all'],'standIns':{}},
     'camera':{'from':[20,24],'at':['plyta_z',60,120,20],'span':1500},
     'scenes':[
      scena('Zdjęcie wydruku',c[:i],{'z_drukarki':ark(X0,978,True),'na_polce':dict(ark(POLKI[0],978,True),opacity=0)},0),
      scena('Czysty arkusz',c[i-1:],{'na_polce':ark(POLKI[0],978,True),'nowy':dict(ark(X0,978,False),opacity=0)},0),
      {'title':'Przejazd 400 mm','seconds':round(T2+1),'expect':[],'inputs':['main.l1 = 320 mm','main.l2 = 320 mm','main.h_blatu = 890 mm'],
       'camera':{'from':[-25,12],'at':[300,0,900],'span':1900},'joints':{j:{'start':round(v,2)} for j,v in s2.items()},'steps':d2}]}
    for s in tab['scenes']:
        for x in s['steps'][:1]: x['button']='Start'
    json.dump(tab,open(kat+'/try_it.tab.txt','w'),ensure_ascii=False,indent=1)
main(sys.argv[1])
