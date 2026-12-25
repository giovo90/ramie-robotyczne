#!/usr/bin/env python3
"""Eksport STEP, STL i 3MF wszystkich części: eksport.py MODEL built.json KATALOG_CAD ; zmienna CAD to polecenie cad"""
import json,re,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
P,BUILT,O=sys.argv[1:4]; CAD=os.environ.get('CAD','cad')
sys.path.insert(0,O+'/tools'); import bom
m=bom.zbierz(BUILT,P+'/main.asm.txt'); tr=str.maketrans('ąćęłńóśźżĄĆĘŁŃÓŚŹŻ×Ø','acelnoszzACELNOSZZxO'); J=[]
for x in m:
    if x['zrodlo'] in('druk','zlecić','ciąć','toczyć'):
        n=f"{x['poz']:02d}_"+re.sub('[^a-z0-9]+','_',x['nazwa'].lower().translate(tr)).strip('_')[:40]; b=x['bryly'][0]
        J.append((['--body',b,'--step',f'{O}/step/{n}.step']))
        if x['zrodlo']=='druk': J.append((['--body',b,'--stl',f'{O}/stl/{n}.stl']))
J+=[['--step',f'{O}/step/00_zlozenie.step'],['--3mf',f'{O}/3mf/druk.3mf']]
def r(a):
    p=subprocess.run([CAD,P]+a,capture_output=True,text=True); f=a[-1]; return (os.path.getsize(f) if os.path.exists(f) else None,f,'' if os.path.exists(f) else (p.stdout+p.stderr)[-300:])
with ThreadPoolExecutor(4) as e:
    for z in e.map(r,J): print(z[0],os.path.basename(z[1]),z[2])
for f in os.listdir(O+'/3mf'):
    if f.endswith('-pla.3mf'): os.remove(f'{O}/3mf/{f}')   # przykładowy wydruk, nie część robota
