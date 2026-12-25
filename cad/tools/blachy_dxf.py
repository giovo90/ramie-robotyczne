#!/usr/bin/env python3
"""DXF 1:1 blach do wycinania laserem, wprost z modelu. Użycie: blachy_dxf.py KATALOG_STEP KATALOG_WYJŚCIOWY
KATALOG_STEP zawiera pliki <bryła>.step (cad --step PLIK --body BRYŁA). Zapisuje *.dxf, zamowienie.md i zamowienie.xlsx.
Warstwa CIECIE: obrys i otwory do wycięcia. Warstwa OTWORY_MALE: otwory o średnicy mniejszej niż grubość blachy."""
import sys,math
import cadquery as cq, ezdxf
from OCP.BRepAdaptor import BRepAdaptor_Curve,BRepAdaptor_Surface
AL='EN AW-6082-T6 (zamiennie 6061-T6)'
T={2.5:'gwint M3',3.3:'gwint M4',4.2:'gwint M5',5.0:'gwint M6'}
# (plik, bryła, kierunek grubości, materiał, sztuk, obróbka po cięciu {średnica z modelu: opis}, uwagi)
CZ=[
 ('plyta_wozkow_X','plyta_g','z',AL,4,{3.3:'gwint M4'},'cztery takie same, pracują parami jedna na drugiej; po gwincie zdjąć zadzior'),
 ('plyta_osi_Z','plyta_z','x',AL,2,T,'dwie jedna na drugiej: skręcić śrubami M4 przez otwory Ø4,8 i gwintować razem'),
 ('blacha_kolumny','blacha_kp','x',AL,2,{3.3:'gwint M4 (tylko w jednej sztuce, pod szynę Z)'},'dwie takie same; prostowana, odchyłka płaskości do 0,5 mm na długości'),
 ('plyta_silnika_X','plyta_mx','z',AL,1,T,''),
 ('plyta_silnika_J1','plyta_m1','z',AL,1,T,'rozstaw otworów przekładni sprawdzić przed zamówieniem (parametr rozstaw_srub)'),
 ('plyta_silnika_J2_J3','plyta_m2','z',AL,2,T,'dwie takie same; rozstaw otworów silnika i przekładni sprawdzić przed zamówieniem (parametr rozstaw_srub)'),
 ('zab_tacy','taca_l','y',AL,2,T,'dwa takie same; górna krawędź bez gratu'),
 ('policzek_zderzak','policzek_l','y',AL,1,T,'niesie klocek śruby prostowania'),
 ('policzek_prosty','policzek_p','y',AL,1,T,''),
 ('nosnik_szczek','nosnik','z',AL,1,T,''),
 ('szczeka_gorna','szczeka_g','z',AL,1,T,''),
 ('zaczep_plyty','zaczep_r','z','stal sprężynowa nierdzewna 1.4310 (C1300 lub twardsza)',15,{},'1 na płytę, 15 = 4 drukarki + 11 w regałach; jedyna część z innej blachy'),
]
OS={'x':((0,1,0),(0,0,1),0),'y':((1,0,0),(0,0,1),1),'z':((1,0,0),(0,1,0),2)}
def kontury(fn,os_):
    """Obrys i otwory z największej płaskiej ściany, krawędzie jako dokładne linie i łuki"""
    s=cq.importers.importStep(fn).val(); u,v,k=OS[os_]; bb=s.BoundingBox(); gr=(bb.xlen,bb.ylen,bb.zlen)[k]
    f=max((f for f in s.Faces() if f.geomType()=='PLANE' and abs(abs(f.normalAt().toTuple()[k])-1)<1e-6),key=lambda f:f.Area())
    P=lambda p:(sum(a*b for a,b in zip((p.X(),p.Y(),p.Z()),u)),sum(a*b for a,b in zip((p.X(),p.Y(),p.Z()),v)))
    out=_druty(f,P); V=f.Area()*gr; pog=[]
    # pogłębienie stożkowe 90°: w DXF zostaje mniejsza średnica, większa idzie do opisu
    st=[]
    for g in s.Faces():
        if g.geomType()!='CONE': continue
        c=BRepAdaptor_Surface(g.wrapped).Cone(); z=[e.Center().toTuple()[k] for e in g.Edges()]; ez=[BRepAdaptor_Curve(e.wrapped) for e in g.Edges() if e.geomType()=='CIRCLE']; q=[a.Circle().Radius() for a in ez]
        st.append((P(c.Axis().Location()),min(q),max(q)))
    for i,seg in enumerate(out):
        c=okrag(seg) if i else None
        m=[x for x in st if c and math.dist(x[0],c[0])<.01]
        if not m: continue
        _,r,R=m[0]; V+=math.pi*(c[1]**2-r*r)*gr-(math.pi*(R-r)/3*(R*R+R*r+r*r)-math.pi*r*r*(R-r)); out[i]=[('O',c[0],r)]; pog.append((round(2*r,2),round(2*R,1)))
    # kontrola: objętość bryły = pole × grubość − pogłębienia
    assert abs(s.Volume()/V-1)<2e-3,(fn,s.Volume(),V)
    return out,gr,pog
def _druty(f,P):
    """Krawędzie ściany jako dokładne linie i łuki, pierwszy jest obrys"""
    out=[]
    for w in [f.outerWire()]+f.innerWires():
        seg=[]
        for e in w.Edges():
            c=BRepAdaptor_Curve(e.wrapped); a,b=c.FirstParameter(),c.LastParameter(); t=e.geomType()
            if t=='LINE': seg.append(('L',P(c.Value(a)),P(c.Value(b))))
            else:
                assert t=='CIRCLE',(fn,t); o=P(c.Circle().Location()); r=c.Circle().Radius()
                if abs(b-a-2*math.pi)<1e-6: seg.append(('O',o,r))
                else: seg.append(('A',o,r,P(c.Value(a)),P(c.Value((a+b)/2)),P(c.Value(b))))
        out.append(seg)
    return out
def okrag(seg):
    if all(s[0] in'OA' for s in seg):
        if len({(round(s[1][0],3),round(s[1][1],3),round(s[2],3)) for s in seg})==1: return seg[0][1],seg[0][2]
def main(step,out):
    wiersze=[]
    for plik,b,k,mat,szt,obr,uw in CZ:
        K,gr,pog=kontury(f'{step}/{b}.step',k); pts=[p for s in K[0] for p in s[1:] if isinstance(p,tuple)] if len(K[0])>1 else []
        lin=[p for s in K[0] for p in ((s[1],s[2]) if s[0]=='L' else (s[3],s[4],s[5]))]; x0=min(p[0] for p in lin); y0=min(p[1] for p in lin); W=max(p[0] for p in lin)-x0; H=max(p[1] for p in lin)-y0
        d=ezdxf.new('R2010'); d.units=ezdxf.units.MM; d.header['$MEASUREMENT']=1; ms=d.modelspace()
        d.layers.add('CIECIE',color=7); d.layers.add('OTWORY_MALE',color=1); q=lambda p:(p[0]-x0,p[1]-y0); licz={}; dl=0
        for i,seg in enumerate(K):
            c=okrag(seg)
            if c and i:
                D=round(2*c[1],2); licz[D]=licz.get(D,0)+1; ms.add_circle(q(c[0]),c[1],dxfattribs={'layer':'OTWORY_MALE' if D<gr-1e-6 else 'CIECIE'}); continue
            if i: licz['fasolka']=licz.get('fasolka',0)+1
            for s in seg:
                if s[0]=='L': ms.add_line(q(s[1]),q(s[2]),dxfattribs={'layer':'CIECIE'})
                else:
                    o,(a,m,b_)=q(s[1]),[q(p) for p in s[3:]]; an=lambda p:math.degrees(math.atan2(p[1]-o[1],p[0]-o[0]))
                    A,M,B=an(a),an(m),an(b_)
                    if (M-A)%360>(B-A)%360: A,B=B,A
                    ms.add_arc(o,s[2],A,B,dxfattribs={'layer':'CIECIE'})
        d.saveas(f'{out}/{plik}.dxf')
        ot=', '.join(f"{n}× {'Ø%g'%D if D!='fasolka' else 'fasolka'}"+(f' ({obr[D]})' if D in obr else '') for D,n in sorted(licz.items(),key=lambda a:str(a[0])))
        for (D,R),n in sorted({x:pog.count(x) for x in pog}.items()): ot+=f'; {n}× Ø{D:g} pogłębić stożkowo 90° do Ø{R:g}'
        if plik=='nosnik_szczek': ot+=' (Ø3,4 od dołu, Ø4,5 od góry)'
        g=2.7e-3 if 'AW' in mat else 7.9e-3; mas=cq.importers.importStep(f'{step}/{b}.step').val().Volume()*g/1000
        wiersze.append((plik+'.dxf',mat,round(gr,2),szt,f'{W:.0f}×{H:.0f}',ot,uw,round(mas,3)))
        m='; '.join(f'Ø{D:g}' for D in licz if D!='fasolka' and D<gr-1e-6); print(plik,f'{W:.2f}x{H:.2f}x{gr:g}',ot,'| mniejsze niż grubość:',m)
    nag=('Plik','Materiał','Grubość [mm]','Sztuk','Wymiar [mm]','Otwory (gwinty wykonać po cięciu)','Uwagi','Masa 1 szt. [kg]')
    with open(out+'/zamowienie.md','w') as f:
        f.write('# Blachy do wycięcia laserem\n\nDXF w skali 1:1, jednostka mm, wymiary nominalne (bez korekty na szczelinę cięcia). Tolerancja ISO 2768-m, otwory +0,2/0, krawędzie bez gratu.\n\n')
        f.write('Wszystkie części aluminiowe są z jednej blachy 5 mm. Pogłębienia i gwinty robi się po cięciu, w DXF jest średnica pod gwint.\n\nWarstwa `CIECIE` to obrys i otwory do wycięcia. Warstwa `OTWORY_MALE` to otwory o średnicy mniejszej niż grubość blachy: jeśli firma nie wytnie ich laserem, ma je wywiercić albo zaznaczyć środki do wiercenia.\n\n')
        f.write('| '+' | '.join(nag)+' |\n|'+'---|'*len(nag)+'\n'); [f.write('| '+' | '.join(str(x).replace('.',',') if isinstance(x,float) else str(x) for x in r)+' |\n') for r in wiersze]
        f.write('\nPliki powstają z modelu: `tools/blachy_dxf.py`.\n')
    from openpyxl import Workbook
    from openpyxl.styles import Font,Alignment
    wb=Workbook(); ws=wb.active; ws.title='Blachy'; ws.append(nag); [ws.append(r) for r in wiersze]
    for c in ws[1]: c.font=Font(bold=True)
    for i,w in enumerate((28,44,10,8,14,60,60,12)): ws.column_dimensions['ABCDEFGH'[i]].width=w
    for r in ws.iter_rows():
        for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
    wb.save(out+'/zamowienie.xlsx')
if __name__=='__main__': main(*sys.argv[1:3])
