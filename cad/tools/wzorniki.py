#!/usr/bin/env python3
"""Wzorniki wiercenia 1:1 na A4 (zwykła drukarka biurowa), położenia otworów czytane z modelu.
Użycie: wzorniki.py KATALOG_STEP main.asm.txt WYNIK.pdf"""
import sys,re,math
import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Surface
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from blachy_dxf import kontury,okrag
F='/usr/share/fonts/truetype/dejavu/DejaVuSans'
pdfmetrics.registerFont(TTFont('D',F+'.ttf')); pdfmetrics.registerFont(TTFont('B',F+'-Bold.ttf'))
def walce(fn,os_,tol=1e-4):
    """Osie walców równoległych do os_: {(średnica, środek)}, bez powtórzeń"""
    s=cq.importers.importStep(fn).val(); out=set()
    for f in s.Faces():
        if f.geomType()!='CYLINDER': continue
        c=BRepAdaptor_Surface(f.wrapped).Cylinder(); d=c.Axis().Direction(); d=(d.X(),d.Y(),d.Z())
        if abs(abs(d['xyz'.index(os_)])-1)>tol: continue
        p=c.Axis().Location(); p=[p.X(),p.Y(),p.Z()]; p.pop('xyz'.index(os_)); out.add((round(2*c.Radius(),2),round(p[0],2),round(p[1],2)))
    return out,s.BoundingBox()
def gniazdo(asm,j):
    """Przesunięcie części względem rodzica z main.asm.txt"""
    t=open(asm).read(); m=re.search(rf'(?:joint j_{j} = .*?origin: |frame m_{j} = place\(origin: )\[([^\]]*)\]',t); return m.group(1).split(', ')
class Str:
    def __init__(s,fn): s.c=canvas.Canvas(fn,pagesize=A4); s.c.setTitle('Wzorniki wiercenia 1:1, ramię robotyczne'); s.n=0; s.punkty=[]
    def strona(s,tyt,ile,op,poziomo=False):
        if s.n: s.c.showPage()
        s.n+=1; s.W,s.H=(297,210) if poziomo else (210,297); s.c.setPageSize((s.W*mm,s.H*mm))
        s.tekst(12,s.H-14,tyt,13,'B'); s.tekst(12,s.H-20.5,ile,9.5,'B'); y=s.H-26
        for l in op: s.tekst(12,y,l,8.5); y-=4.4
        # kontrola skali w obu osiach
        s.linia(12,10,112,10,.35); s.linia(12,8,12,12,.35); s.linia(112,8,112,12,.35); s.tekst(14,11.5,'KONTROLA SKALI: 100,0 mm. Drukuj „rozmiar rzeczywisty / 100 %”, bez dopasowania do strony',7)
        x=s.W-7; s.linia(x,20,x,120,.35); s.linia(x-2,20,x+2,20,.35); s.linia(x-2,120,x+2,120,.35)
        s.c.saveState(); s.c.translate((x-1.5)*mm,45*mm); s.c.rotate(90); s.c.setFont('D',7); s.c.drawString(0,0,'KONTROLA SKALI: 100,0 mm'); s.c.restoreState()
        s.tekst(s.W-60,6,f'Strona {s.n}, wymiary z modelu CAD',6.5)
    def tekst(s,x,y,t,r=8,f='D',kat=0,sr=False):
        s.c.saveState(); s.c.translate(x*mm,y*mm); s.c.rotate(kat); s.c.setFont(f,r); (s.c.drawCentredString if sr else s.c.drawString)(0,0,t); s.c.restoreState()
    def linia(s,x1,y1,x2,y2,g=.25,kr=None):
        s.c.setLineWidth(g*mm*.7); s.c.setDash(*(kr or ([],0))); s.c.line(x1*mm,y1*mm,x2*mm,y2*mm); s.c.setDash([],0)
    def prost(s,x,y,w,h,g=.25,kr=None): s.c.setLineWidth(g*mm*.7); s.c.setDash(*(kr or ([],0))); s.c.rect(x*mm,y*mm,w*mm,h*mm); s.c.setDash([],0)
    def otwor(s,x,y,d,op='',dx=3.5,dy=3,r=5):
        s.c.setLineWidth(.1*mm); s.c.circle(x*mm,y*mm,d/2*mm); s.linia(x-r,y,x+r,y,.12); s.linia(x,y-r,x,y+r,.12); s.punkty.append((s.n,x,y,d))
        if op: s.tekst(x+dx,y+dy,op,6.5)
KR=([3,2],0)
def main(step,asm,out):
    p=Str(out)
    # 1. profil ramienia
    ot,bb=walce(f'{step}/profil_1l.step','y'); L=bb.xlen
    ot=sorted({(round(x-bb.xmin,2),round(z,2)) for d,x,z in ot if d==6}); kon=[(x,z) for x,z in ot if x<100]; dr=sorted((round(L-x,2),z) for x,z in ot if x>=100)
    assert len(ot)==12 and dr==kon,(ot,'końce profilu mają być symetryczne')
    dl=max(x for x,_ in kon)+12
    p.strona('Profil ramienia 20×40: otwory Ø6 na wylot',f'Wydrukuj 4 razy (8 wzorników: oba końce czterech profili L = {L:g} mm)',
      ['Wytnij po linii ciągłej, zagnij po kreskowanych. Zakładkę „CZOŁO” dociśnij do uciętego końca profilu, bok A i bok B',
       'przylegają do boków 40 mm. Przyklej taśmą. Przenieś linie otworów na wargi rowka i napunktuj.',
       'Wierć Ø6 na wylot, na wiertarce stołowej: rowek 6 mm prowadzi wiertło w poprzek, wzornik ustala tylko odległość od czoła.',
       'Kontrola: oba profile jednego ramienia złóż bokami, otwory mają się pokrywać do 0,5 mm.'])
    for y0 in (30,143):
        x0=48; h=100
        p.linia(x0,y0,x0+dl,y0,.35); p.linia(x0,y0+h,x0+dl,y0+h,.35); p.linia(x0+dl,y0,x0+dl,y0+h,.35); p.linia(x0,y0+40,x0,y0+h,.35)
        p.linia(x0,y0,x0,y0+40,.25,KR); p.prost(x0-18,y0+1,18,38,.35); p.tekst(x0-9,y0+20,'CZOŁO',8,'B',90,True)
        for f in(40,60): p.linia(x0,y0+f,x0+dl,y0+f,.25,KR)
        for n,yy in(('BOK A',y0+20),('GÓRA',y0+50),('BOK B',y0+80)): p.tekst(x0+38,yy-1.2,n,9,'B',0,True)
        for x,z in kon:
            for yy in(y0+z,y0+100-z): p.otwor(x0+x,yy,6)
            if z==kon[0][1]:
                for a,b in((0,40),(60,100)): p.linia(x0+x,y0+a,x0+x,y0+b,.1)
                p.tekst(x0+x,y0+51.5,f'{x:g}',7,'D',0,True); p.linia(x0+x,y0+42,x0+x,y0+50,.1)
        p.tekst(x0+dl-16,y0+45,'mm od czoła',6)
    # 2. blat
    kx=float(gniazdo(asm,'kotwa_p')[0]); blat=2600.; ot,_=walce(f'{step}/kotwa_p.step','z'); ot=sorted((d,round(blat-kx-x,2),y) for d,x,y in ot if d in(8.5,5.5)); assert len(ot)==3,ot
    ry=float(gniazdo(asm,'szyna_g1')[1]); rk=blat-abs(float(gniazdo(asm,'szyna_g1')[0]))
    p.strona('Narożniki blatu od spodu: kotwa pasa i koniec szyny X','Wydrukuj 1 raz (lewy i prawy przedni narożnik, przykładane od spodu blatu)',
      ['Wytnij, przyłóż od spodu, zagnij zakładki w górę i dociśnij do przedniej krawędzi i do czoła blatu. Napunktuj środki.',
       'Ø9 na wylot przez blat (M8), Ø otworu pod wkładki M5 według wkładek (zwykle 6,5–7 mm, głębokość 14 mm, nie na wylot).',
       'Szare pole to podstawa szyny HGR15, na górze i na dole w tym samym miejscu.','Szyna jest swoim wzornikiem: dosuń ją do linii i punktuj przez jej otwory.'])
    for lewy,y0 in((True,152),(False,30)):   # widok od spodu: lewy narożnik stołu ma czoło po prawej
        w,h=122,96; x0=60 if lewy else 40; X=(lambda a:x0+w-a) if lewy else (lambda a:x0+a)
        p.prost(x0,y0,w,h,.35); p.prost(x0,y0-14,w,14,.35); p.linia(x0,y0,x0+w,y0,.3,KR); xz=x0+w if lewy else x0-14; p.prost(xz,y0,14,h,.35); xe=X(0); p.linia(xe,y0,xe,y0+h,.3,KR)
        p.tekst(x0+w/2,y0-8.5,'ZAGNIJ W GÓRĘ: PRZEDNIA KRAWĘDŹ BLATU',8,'B',0,True); p.tekst(xz+8,y0+h/2,'ZAGNIJ W GÓRĘ: CZOŁO BLATU',8,'B',90,True)
        a,b=sorted((X(rk),X(w))); p.c.setFillGray(.85); p.c.rect(a*mm,(y0+ry-7.5)*mm,(b-a)*mm,15*mm,stroke=1,fill=1); p.c.setFillGray(0); p.linia(min(X(0),X(w)),y0+ry,max(X(0),X(w)),y0+ry,.1,([6,2,1,2],0))
        p.tekst(x0+w/2,y0+h/2+3,'NAROŻNIK '+('LEWY' if lewy else 'PRAWY')+' STOŁU, SPÓD',9,'B',0,True)
        for d,x,y in ot:
            n='M8 na wylot' if d>8 else 'wkładka M5'; p.otwor(X(x),y0+y,d,'',r=8); p.tekst(X(x),y0+y-11,f'{n}: {x:g} od czoła, {y:g} od krawędzi',6.5,'D',0,True) if d>8 else p.tekst(X(x),y0+y-9,f'{n}: {x:g} / {y:g}',6.5,'D',0,True)
    # 3. wał J3
    ot,_=walce(f'{step}/kolo_j3.step','y'); hz=[z for d,x,z in ot if d==4.3]; assert len(set(hz))==1; w0=[float(v) for v in gniazdo(asm,'wal_j3')]; k0=[float(v) for v in gniazdo(asm,'kolo_j3')]
    _,bw=walce(f'{step}/wal_j3.step','z'); od=round(w0[2]+bw.zmax-(k0[2]+hz[0]),2); D=round(bw.xlen,2); ob=math.pi*D
    p.strona('Wał J3 Ø20: dwa gwinty M4 pod koło pasowe','Wydrukuj 1 raz (dwa paski, jeden na zapas)',
      ['Wytnij, owiń wokół górnego końca wału, linie „STYK” mają się zejść. Górna krawędź paska równo z końcem wału.','Napunktuj oba środki, wierć Ø3,3 tylko przez ściankę, gwint M4.'])
    for i,x0 in enumerate((25,110)):
        y0=180; p.prost(x0,y0,ob,40,.35); p.prost(x0+ob,y0,8,40,.2); p.tekst(x0+ob+5,y0+20,'zakładka do sklejenia',6,'D',90,True); p.tekst(x0+3,y0+3,'STYK',6,'D',90); p.tekst(x0+ob/2,y0+42,'GÓRNY KONIEC WAŁU',8,'B',0,True)
        for a in(.25,.75): p.otwor(x0+a*ob,y0+40-od,3.3); p.tekst(x0+a*ob,y0+40-od-9,f'{od:g} mm od końca'.replace('.',','),6.5,'D',0,True)
        p.tekst(x0+ob/2,y0+8,f'obwód {ob:.2f} mm'.replace('.',','),6.5,'D',0,True)
    # 4. płyty 10 mm, gdy firma nie wytnie małych otworów
    for b,os_,n,szt in(('plyta_g','z','Płyta wózków X, 276×94×10',2),('plyta_z','x','Płyta osi Z, 100×162×10',1)):
        K,gr=kontury(f'{step}/{b}.step',os_); lin=[q for s in K[0] for q in((s[1],s[2]) if s[0]=='L' else (s[3],s[5]))]; ax=min(q[0] for q in lin); ay=min(q[1] for q in lin); w=max(q[0] for q in lin)-ax; h=max(q[1] for q in lin)-ay
        poz=w>190; p.strona(n+': otwory',f'Wydrukuj {szt} raz'+('y' if szt>1 else '')+', tylko jeśli firma laserowa nie wytnie małych otworów',['Wytnij po obrysie, przyklej do blachy równo z krawędziami, napunktuj środki. Obok otworu: średnica wiertła i gwint.'],poz)
        x0=(p.W-w)/2 if poz else 40; y0=45
        p.c.setLineWidth(.2*mm)
        for s in K[0]:
            if s[0]=='L': p.linia(x0+s[1][0]-ax,y0+s[1][1]-ay,x0+s[2][0]-ax,y0+s[2][1]-ay,.3)
            else:
                cx,cy=s[1][0]-ax,s[1][1]-ay; A,M,B=[math.degrees(math.atan2(q[1]-ay-cy,q[0]-ax-cx)) for q in s[3:]]; e=(B-A+180)%360-180; p.c.arc((x0+cx-s[2])*mm,(y0+cy-s[2])*mm,(x0+cx+s[2])*mm,(y0+cy+s[2])*mm,A,e)
        for seg in K[1:]:
            c=okrag(seg); D=round(2*c[1],2); p.otwor(x0+c[0][0]-ax,y0+c[0][1]-ay,D,{4.2:'Ø4,2 M5',3.3:'Ø3,3 M4'}.get(D,f'Ø{D:g}'.replace('.',',')),2.5,3.3)
    p.c.save(); return p
if __name__=='__main__': main(*sys.argv[1:4])
