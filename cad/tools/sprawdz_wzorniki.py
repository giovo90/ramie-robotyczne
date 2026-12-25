#!/usr/bin/env python3
"""Niezależna kontrola: czyta gotowy PDF i DXF, mierzy położenia okręgów i porównuje z modelem.
Użycie: sprawdz_wzorniki.py KATALOG_STEP WZORNIKI.pdf KATALOG_DXF"""
import sys,pdfplumber,ezdxf,math
import cadquery as cq
from collections import Counter
from wzorniki import walce
step,pdf,dxf=sys.argv[1:4]; mm=72/25.4; bl=0
with pdfplumber.open(pdf) as d:
    okr=[[((c['x0']+c['x1'])/2/mm,float(s.height)/mm-(c['top']+c['bottom'])/2/mm,(c['x1']-c['x0'])/mm) for c in s.curves if abs((c['x1']-c['x0'])-(c['bottom']-c['top']))<.01 and c['x1']-c['x0']<40 and len(c['pts'])>4] for s in d.pages]
    skala=[max((abs(l['x1']-l['x0'])/mm for l in s.lines if abs(l['top']-l['bottom'])<.01 and abs(float(s.height)-l['top']-10*mm)<1)) for s in d.pages]
print('Podziałka kontrolna na stronach [mm]:',[round(x,3) for x in skala]); bl=max(bl,*[abs(x-100) for x in skala])
# strona 1: każdy wzornik ma mieć otwory w tych samych miejscach co profil, od czoła (x0=48) i od krawędzi boku
ot,bb=walce(step+'/profil_1l.step','y'); mod=sorted({(round(x-bb.xmin,2),round(z,2)) for D,x,z in ot if D==6 and x-bb.xmin<100}); mod2=sorted({(round(bb.xmax-x,2),round(z,2)) for D,x,z in ot if D==6 and bb.xmax-x<100}); assert mod==mod2 and len(mod)==6
for y0 in(30,143):
    A=sorted((round(x-48,2),round(y-y0,2)) for x,y,_ in okr[0] if y0<y<y0+40); B=sorted((round(x-48,2),round(100-(y-y0),2)) for x,y,_ in okr[0] if y0+60<y<y0+100)
    for S in(A,B):
        assert len(S)==6; e=max(math.dist(a,b) for a,b in zip(S,mod)); bl=max(bl,e); print(f'Profil, wzornik od y={y0}: 6 otworów, największa odchyłka {e:.3f} mm')
# strony blach: położenia otworów jak w modelu
from blachy_dxf import CZ,kontury,okrag
import re
with pdfplumber.open(pdf) as d: tyt=[(s.extract_text() or '').split('\n')[0] for s in d.pages]
for str_,t in enumerate(tyt[2:],2):
    plik,b,os_=next(c[:3] for c in CZ if t.startswith(c[0].replace('_',' ')+',')); K,gr,_=kontury(f'{step}/{b}.step',os_)
    M=sorted((round(c[0][0],2),round(c[0][1],2)) for c in map(okrag,K[1:]) if c and c[1]<7.5); S=sorted((round(x,2),round(y,2)) for x,y,d in okr[str_] if d<15); assert len(M)==len(S),(b,len(M),len(S))
    dx,dy=S[0][0]-M[0][0],S[0][1]-M[0][1]; e=max(min(math.dist((x-dx,y-dy),m) for m in M) for x,y in S); bl=max(bl,e); print(f'{b}: {len(S)} otworów, największa odchyłka {e:.3f} mm')
# DXF: pole konturów razy grubość = objętość bryły w modelu
for plik,b,k,*_ in CZ:
    m=ezdxf.readfile(f'{dxf}/{plik}.dxf').modelspace(); s=cq.importers.importStep(f'{step}/{b}.step').val(); bx=s.BoundingBox(); gr=(bx.xlen,bx.ylen,bx.zlen)['xyz'.index(k)]
    from ezdxf import path
    from shapely.geometry import LineString,Polygon,Point
    from shapely.ops import polygonize,unary_union
    L=[LineString([(round(p.x,5),round(p.y,5)) for p in path.make_path(e).flattening(.001)]) for e in m if e.dxftype()!='CIRCLE']; po=sorted(polygonize(L),key=lambda p:-Polygon(p.exterior).area); pole=po[0].area-sum(math.pi*e.dxf.radius**2 for e in m if e.dxftype()=='CIRCLE')
    pog=kontury(f'{step}/{b}.step',k)[2]; V=pole*gr-sum(math.pi*((R-r)/3*(R*R+R*r+r*r)-r*r*(R-r)) for r,R in((a/2,c/2) for a,c in pog)); e=abs(V/s.Volume()-1); print(f'{plik}.dxf: pole {pole:.1f} mm2, różnica objętości {e*100:.3f} %, elementy {dict(Counter(x.dxf.layer for x in m))}'); assert e<2e-3
print(f'WYNIK: największa odchyłka wzorników {bl:.3f} mm'); assert bl<.05
