#!/usr/bin/env python3
"""Rysunek złożeniowy 2D: rysunek.py zlozenie.step built.json main.asm.txt pozycje.json KATALOG
Trzy arkusze A1 (DXF do edycji, PDF, SVG). Krawędzie liczy HLR z bryły STEP, numery pozycji są z BOM."""
import sys,json,math,os,datetime,subprocess
import numpy as np
from robot import Robot
from zloz import ik,WX,WY,WYR,ZR,T_ST,DRUK,REGAL,POLKI
import cadquery as cq
from OCP.HLRBRep import HLRBRep_PolyAlgo,HLRBRep_PolyHLRToShape
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.gp import gp_Ax2,gp_Pnt,gp_Dir,gp_Trsf,gp_Pln
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform,BRepBuilderAPI_MakeFace
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.TopLoc import TopLoc_Location
import ezdxf
from ezdxf.enums import TextEntityAlignment as TA
def trsf(M):
    t=gp_Trsf(); t.SetValues(*[float(v) for v in M[:3,:4].ravel()]); return t
def bryly(step,r):
    """Dopasowuje bryły STEP do nazw przez obrys w pozycji z modelu"""
    sol=cq.importers.importStep(step).solids().vals(); T=r.T(r.q0); out={n:[] for n in r.body}
    B={n:r.bb(n,T[r.grupa[n]]) for n in r.body}
    N=list(B); lo=np.array([B[n][0] for n in N]); hi=np.array([B[n][1] for n in N])
    for s in sol:
        b=s.BoundingBox(0.05); a=np.array([b.xmin,b.ymin,b.zmin]); c=np.array([b.xmax,b.ymax,b.zmax])
        d=np.abs(lo-a).max(1)+np.abs(hi-c).max(1); i=int(d.argmin())
        if d[i]>6:   # część z kilku brył: najmniejszy obrys, który ją zawiera
            ok=np.where((lo-1.5<=a).all(1)&(hi+1.5>=c).all(1))[0]; assert len(ok),(a,c); i=min(ok,key=lambda k:np.prod(hi[k]-lo[k]))
        out[N[i]].append(s)
    br=[n for n in N if not out[n]]; print('brył STEP',len(sol),'bez bryły:',br); return out
class Scena:
    def __init__(s,r,sh,q,nazwy):
        s.r=r; T=r.T(q); s.M={n:T[r.grupa[n]]@np.linalg.inv(r.T(r.q0)[r.grupa[n]]) for n in nazwy}; s.W={n:T[r.grupa[n]]@r.M0[n] for n in nazwy}; s.sh=sh; s.n=nazwy
    def ksztalty(s,n):
        t=trsf(s.M[n]); return [BRepBuilderAPI_Transform(x.wrapped,t,True).Shape() for x in s.sh[n]]
WID={'przod':((0,-1,0),(1,0,0)),'gora':((0,0,1),(1,0,0)),'lewy':((-1,0,0),(0,-1,0)),'prawy':((1,0,0),(0,1,0))}
def rzut(P,wid):
    n,x=map(np.array,WID[wid]); y=np.cross(n,x); return np.stack([P@x,P@y,P@n],-1)
def hlr(shapes,wid,tol=0.4):
    n,x=WID[wid]; A=HLRBRep_PolyAlgo(); 
    for s in shapes: BRepMesh_IncrementalMesh(s,tol,False,0.35); A.Load(s)
    A.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0,0,0),gp_Dir(*n),gp_Dir(*x)))); A.Update(); H=HLRBRep_PolyHLRToShape(); H.Update(A); seg=[]
    for f in (H.VCompound,H.OutLineVCompound):
        c=f()
        if c is None or c.IsNull(): continue
        for e in cq.Shape.cast(c).Edges():
            a,b=e.startPoint(),e.endPoint(); seg.append((a.x,a.y,b.x,b.y))
    return seg
def lacz(seg,eps=0.02):
    """Skleja odcinki w łamane, żeby DXF był lekki"""
    k=lambda x,y:(round(x/eps),round(y/eps)); G={}; use=set(); S=[]
    for a in {tuple(sorted((k(s[0],s[1]),k(s[2],s[3])))) for s in seg}:
        if a[0]!=a[1]: S.append(a)
    for i,(a,b) in enumerate(S): G.setdefault(a,[]).append(i); G.setdefault(b,[]).append(i)
    out=[]
    for i in range(len(S)):
        if i in use: continue
        use.add(i); L=list(S[i])
        for konc in (1,0):
            while True:
                p=L[-1] if konc else L[0]; c=[j for j in G[p] if j not in use]
                if len(G[p])!=2 or not c: break
                use.add(c[0]); a,b=S[c[0]]; o=b if a==p else a; L.append(o) if konc else L.insert(0,o)
        P=[(x*eps,y*eps) for x,y in L]; Q=[P[0]]
        for a,b,c in zip(P,P[1:],P[2:]):
            if abs((b[0]-Q[-1][0])*(c[1]-Q[-1][1])-(b[1]-Q[-1][1])*(c[0]-Q[-1][0]))>0.02*math.dist(Q[-1],c): Q.append(b)
        out.append(Q+[P[-1]])
    return out
class Arkusz:
    W,H=841,594
    def __init__(s,nr,ile,tytul,skala):
        s.d=ezdxf.new('R2018',setup=True); s.d.units=4; s.m=s.d.modelspace(); s.nr=nr
        s.d.styles.add('PL',font='DejaVuSans.ttf')
        for n,c,w in (('KRAWEDZIE',7,35),('PRZEKROJ',7,50),('KRESKOWANIE',8,13),('WYMIARY',5,18),('POZYCJE',1,18),('OSIE',3,18),('RAMKA',7,50),('TEKST',7,25),('CIENKIE',8,18)): s.d.layers.add(n,color=c,lineweight=w,linetype='CENTER' if n=='OSIE' else 'Continuous')
        s.ds={}; R=lambda *a,l='RAMKA':s.m.add_lwpolyline(a,close=True,dxfattribs={'layer':l})
        R((10,10),(s.W-10,10),(s.W-10,s.H-10),(10,s.H-10)); x,y=s.W-10-190,10; R((x,y),(s.W-10,y),(s.W-10,y+52),(x,y+52))
        for h in (13,26): s.linia((x,y+h),(s.W-10,y+h),'RAMKA')
        s.linia((x+95,y),(x+95,y+26),'RAMKA')
        s.t((x+4,y+41),'Robot SCARA na szynie, 4 drukarki MK4',5.5); s.t((x+4,y+30.5),tytul,4.5)
        s.t((x+4,y+17.5),f'Skala {skala}',4); s.t((x+99,y+17.5),f'Arkusz {nr} z {ile}, format A1',4)
        s.t((x+4,y+4.5),'Wymiary w mm, rzutowanie E',3.5); s.t((x+99,y+4.5),f'{datetime.date.today()}  wersja 4',3.5)
    def linia(s,a,b,l='CIENKIE'): s.m.add_line(a,b,dxfattribs={'layer':l})
    def t(s,p,txt,h=3.5,al=TA.LEFT,l='TEKST'): s.m.add_text(txt,height=h,dxfattribs={'style':'PL','layer':l}).set_placement(p,align=al)
    def widok(s,seg,p0,sk,srodek):
        """p0: gdzie na arkuszu leży punkt srodek (układ rzutu)"""
        f=lambda x,y:(p0[0]+(x-srodek[0])*sk,p0[1]+(y-srodek[1])*sk)
        for L in lacz([[v*sk for v in q] for q in seg]):
            P=[(p0[0]+x-srodek[0]*sk,p0[1]+y-srodek[1]*sk) for x,y in L]
            if sum(math.dist(a,b) for a,b in zip(P,P[1:]))>0.15: s.m.add_lwpolyline(P,dxfattribs={'layer':'KRAWEDZIE'})
        return f
    def wym(s,a,b,odl,kat=0,sk=1,txt=None):
        """a, b na arkuszu; odl: położenie linii wymiarowej (współrzędna y dla kat 0, x dla kat 90)"""
        n=f'W{round(1/sk)}'
        if n not in s.ds:
            s.d.dimstyles.duplicate_entry('EZDXF',n); st=s.d.dimstyles.get(n); s.ds[n]=1
            for k,v in dict(dimtxt=3.2,dimasz=2.6,dimexe=1.2,dimexo=1,dimgap=.8,dimlfac=1/sk,dimdec=0,dimtad=1,dimtxsty='PL',dimblk='',dimscale=1,dimclrt=5,dimclrd=5,dimclre=5,dimrnd=0,dimtih=0,dimtoh=0).items(): st.set_dxf_attrib(k,v)
        base=(0,odl) if kat==0 else (odl,0)
        s.m.add_linear_dim(base=base,p1=a,p2=b,angle=kat,dimstyle=n,text=txt or '<>',dxfattribs={'layer':'WYMIARY'}).render()
    def balony(s,wid,xl,xr,y0,y1,nad=None):
        """wid: {poz:(x,y)} punkty na arkuszu; kolumny balonów na xl i xr"""
        P=sorted(wid.items(),key=lambda k:k[1][0]); L=P[:len(P)//2]; Pp=P[len(P)//2:]
        for lst,xb in ((L,xl),(Pp,xr)):
            lst=sorted(lst,key=lambda k:k[1][1]); n=len(lst)
            if not n: continue
            kr=max(9.2,min(16,(y1-y0)/max(n-1,1))); c=np.clip(np.mean([p[1][1] for p in lst]),y0+kr*(n-1)/2,max(y0+kr*(n-1)/2,y1-kr*(n-1)/2)); ys=[c+(i-(n-1)/2)*kr for i in range(n)]
            for (poz,p),y in zip(lst,ys):
                d=np.array([p[0]-xb,p[1]-y]); d=d/np.linalg.norm(d)
                s.linia((xb+4.2*d[0],y+4.2*d[1]),p,'POZYCJE'); s.m.add_circle((xb,y),4.2,dxfattribs={'layer':'POZYCJE'}); s.m.add_circle(p,.55,dxfattribs={'layer':'POZYCJE'}); s.t((xb,y),str(poz),3.6,TA.MIDDLE_CENTER)
    def tabela(s,x,y,kol,wier,h=5.4):
        for i,w in enumerate(wier):
            cx=x
            for (szer,al),v in zip(kol,w):
                s.t((cx+1.2 if al=='l' else cx+szer/2,y-(i+1)*h+1.5),str(v),2.9 if i else 3.1,TA.LEFT if al=='l' else TA.CENTER); cx+=szer
            s.linia((x,y-(i+1)*h),(x+sum(k[0] for k in kol),y-(i+1)*h),'RAMKA' if i==0 else 'CIENKIE')
        cx=x; b=y-len(wier)*h; s.linia((x,y),(x+sum(k[0] for k in kol),y),'RAMKA')
        for szer,_ in list(kol)+[(0,0)]: s.linia((cx,y),(cx,b)); cx+=szer
    def zapisz(s,kat):
        from ezdxf.addons.drawing import RenderContext,Frontend,layout,config; from ezdxf.addons.drawing.svg import SVGBackend
        n=f'{kat}/zlozenie_{s.nr}'; s.d.saveas(n+'.dxf'); b=SVGBackend(); c=config.Configuration(background_policy=config.BackgroundPolicy.WHITE,color_policy=config.ColorPolicy.COLOR,lineweight_scaling=1,min_lineweight=.12)
        Frontend(RenderContext(s.d),b,config=c).draw_layout(s.m); open(n+'.svg','w').write(b.get_string(layout.Page(s.W,s.H,layout.Units.mm,margins=layout.Margins.all(10)),settings=layout.Settings(fit_page=False,scale=1)))
        import cairosvg; cairosvg.svg2pdf(url=n+'.svg',write_to=n+'.pdf'); return n+'.pdf'
def widoczne(sc,wid,poz,kr=2.0,n=120000):
    """Dla każdej pozycji punkt leżący na widocznej powierzchni (bufor głębokości z siatek)"""
    P=[];I=[]; rng=np.random.default_rng(1)
    for k,b in enumerate(sc.n):
        V,F=sc.r.shape[sc.r.body[b]]; W=sc.W[b]; V=rzut(V@W[:3,:3].T+W[:3,3],wid); A,B,C=V[F[:,0]],V[F[:,1]],V[F[:,2]]
        a=np.linalg.norm(np.cross(B-A,C-A),axis=1); m=int(min(n,a.sum()/2/kr**2*8)+500); t=rng.choice(len(F),m,p=a/a.sum()); u,v=rng.random((2,m)); z=u+v>1; u[z],v[z]=1-u[z],1-v[z]
        P.append(A[t]+u[:,None]*(B-A)[t]+v[:,None]*(C-A)[t]); I.append(np.full(m,k))
    P=np.concatenate(P); I=np.concatenate(I); o=P[:,:2].min(0); g=((P[:,:2]-o)/kr).astype(int); Z={}
    kl=g[:,0]*100000+g[:,1]; s=np.lexsort((P[:,2],kl)); ost=np.r_[kl[s][1:]!=kl[s][:-1],True]; s=s[ost]
    ob=np.full(g.max(0)+3,-1); ob[g[s,0]+1,g[s,1]+1]=[poz.get(sc.n[i],-1) for i in I[s]]
    from scipy.ndimage import distance_transform_edt as edt
    out={}
    for p in {poz[b] for b in sc.n if b in poz}:
        m=ob==p
        if m.sum()<4: continue
        d=edt(m); i=np.unravel_index(d.argmax(),d.shape); out[p]=(d.max()*kr,((i[0]-.5)*kr+o[0],(i[1]-.5)*kr+o[1]))
    return out
def main(step,built,asm,pozj,kat):
    r=Robot(built,asm); sh=bryly(step,r); poz=json.load(open(pozj)); os.makedirs(kat,exist_ok=True); import bom; B={x['poz']:x for x in bom.zbierz(built,asm)}; pdf=[]
    st=dict(r.q0); st.update(os_x=DRUK[1]+550-WX,posuw=292); a=ik(WX,WY,90); st.update(j1=a[0],j2=a[1],j3=a[2],os_z=T_ST-ZR)
    ruch=[n for n in r.body if r.grupa[n]!='stale']; stale=[n for n in r.body if r.grupa[n]=='stale']
    # ---- arkusz 1: układ ogólny 1:10
    k=.1; sc=Scena(r,sh,st,[n for n in r.body if not n.startswith('wydruk_r')]); al=[x for n in sc.n for x in sc.ksztalty(n)]; A=Arkusz(1,3,'Układ ogólny','1:10')
    f=A.widok(hlr(al,'przod',1.2),(300,345),k,(0,0)); g=A.widok(hlr(al,'gora',1.2),(300,190),k,(0,0)); b=A.widok(hlr(al,'lewy',1.2),(700,345),k,(0,0))
    for t,x,y in (('Widok z przodu',300,522),('Widok z góry',300,298),('Widok z lewej',662,522)): A.t((x,y),t,5,TA.CENTER)
    W=lambda *a,**q:A.wym(*a,sk=k,**q)
    W(f(-2600,0),f(2600,0),334); W(f(2600,0),f(2600,890),572,90); W(f(-2600,858),f(-2600,890),30,90,txt='32')
    X=st['os_x']; zz=r.bb('profil_kp',np.eye(4)); W(b(125,zz[0][2]),b(125,zz[1][2]),b(480,0)[0],90); W(b(125,0),b(125,zz[0][2]),b(480,0)[0],90)
    W(g(-2500,30),g(2500,30),g(0,-520)[1],txt='szyny HGR15: 5000')
    W(g(2600,0),g(2600,900),588,90); W(g(2600,0),g(2600,345),574,90)
    p=[-2600]+DRUK+[REGAL]+POLKI
    for u,v in zip(p,p[1:]): W(g(u,900),g(v,900),g(0,1010)[1])
    # zakres pionowy
    L=b(-420,0)[0]
    for z,t in ((ZR+400,'+400'),(ZR,'0'),(ZR-400,'-400')): A.linia((b(330,0)[0]-60,b(0,z)[1]),(b(-330,0)[0]+66,b(0,z)[1]),'OSIE'); A.t((b(330,0)[0]-62,b(0,z)[1]-1.5),t,3.5,TA.RIGHT)
    W((b(330,0)[0]-52,b(0,ZR)[1]),(b(330,0)[0]-52,b(0,ZR+400)[1]),b(330,0)[0]-52,90); W((b(330,0)[0]-52,b(0,ZR-400)[1]),(b(330,0)[0]-52,b(0,ZR)[1]),b(330,0)[0]-52,90)
    W(b(0,0),b(-900,0),330); W(b(-250,0),b(-250-70,0),338,txt='70')
    A.tabela(30,130,[(70,'l'),(130,'l')],[('Dane',''),('Skok X','4630, limity −2150 … 2480'),('Skok Z','800 (±400 od środka blatu)'),('Ramię','L1 = L2 = 320'),('Zasięg','600 w głąb stołu, 200 przed krawędź'),('Udźwig','1 kg wydruku + arkusz'),('Arkusz','przód 345 od krawędzi, spód 88 nad blatem'),('Napędy','X: NEMA23, reszta: 5 × NEMA17 z MK3'),('Masa jezdna','ok. 22 kg bez ładunku')])
    A.tabela(250,130,[(12,'c'),(100,'l'),(14,'c')],[('Poz.','Nazwa','Szt.')]+[(p,B[p]['nazwa'],B[p]['szt']) for p in (1,2,17,18,19,58,59,60,61,62,63)])
    wd=widoczne(Scena(r,sh,st,stale),'gora',{n:p for n,p in poz.items() if p in(1,2,17,18,58,59,60,61,62,63)},4)
    A.balony({p:g(*v[1]) for p,v in wd.items()},24,604,150,280); pdf.append(A.zapisz(kat))
    # ---- arkusz 2: robot 1:5
    k=.2; ro=[n for n in ruch if n not in('wydruk_r',)]; q=dict(r.q0); sc=Scena(r,sh,q,ro); al=[x for n in ro for x in sc.ksztalty(n)]; X=q['os_x']; A=Arkusz(2,3,'Robot, pozycja przejazdu','1:5')
    W=lambda *a,**w:A.wym(*a,sk=k,**w); T_=890
    pr=(150,390); lw=(405,390); go=(150,165)
    f=A.widok(hlr(al,'przod'),pr,k,(X,T_)); b=A.widok(hlr(al,'lewy'),lw,k,(0,T_)); g=A.widok(hlr(al,'gora'),go,k,(X,0))
    for c,F,o in (('przod',f,(X-430,X+480)),('lewy',b,(-330,330))):
        for z in (858,890): A.linia(F(o[0],z),F(o[1],z),'CIENKIE')
    A.linia(g(X-430,0),g(X+480,0),'CIENKIE'); A.t(g(X+300,6),'krawędź blatu',3)
    for t,x,y in (('Widok z przodu',150,556),('Widok z lewej',405,556),('Widok z góry',150,262)): A.t((x,y),t,5,TA.CENTER)
    ALL={n:r.bb(n,r.T(q)[r.grupa[n]]) for n in ro}; lo=np.min([v[0] for v in ALL.values()],0); hi=np.max([v[1] for v in ALL.values()],0)
    W(b(-300,lo[2]),b(-300,hi[2]),b(-345,0)[0],90); W(f(ALL['wozek_g1'][0][0]+30.7,900),f(ALL['wozek_g2'][0][0]+30.7,900),f(0,1420)[1],txt='200')
    W(b(-30,890),b(85,890),f(0,280)[1],txt='115')
    W(b(-30,858),b(-30,890),b(-250,0)[0],90,txt='32')
    vis={}
    for w,F,xl,xr,y0,y1 in (('przod',f,38,262,275,545),('lewy',b,300,498,275,545),('gora',g,38,262,45,255)):
        for p,v in widoczne(sc,w,poz).items(): vis.setdefault(p,[]).append((v[0],w,F(*v[1])))
    wyb={}; 
    for p,l in vis.items():
        s_=max(l); wyb.setdefault(s_[1],{})[p]=s_[2]
    A.balony(wyb.get('przod',{}),38,268,285,545); A.balony(wyb.get('lewy',{}),312,498,285,545); A.balony(wyb.get('gora',{}),38,268,35,255)
    ni=sorted({poz[n] for n in ro}-set(vis)); poz2=[p for p in sorted({poz[n] for n in ro})]
    A.tabela(520,580,[(12,'c'),(92,'l'),(12,'c'),(30,'c'),(155,'l')],[('Poz.','Nazwa','Szt.','Źródło','Specyfikacja')]+[(p,B[p]['nazwa'],B[p]['szt'],B[p]['zrodlo'],B[p]['spec'][:72]) for p in poz2],h=7.6)
    A.t((300,60),'Pozycje '+', '.join(map(str,ni))+': patrz arkusz 3 (26 siedzi w głowicach 8 i 9, 53 w zabieraku 52, 55 przy napinaczu 54)' if ni else '',3.5); A.t((300,53),'Śruby i elektronika: poz. 101–215 w bom.xlsx',3.5); pdf.append(A.zapisz(kat)); print('niewidoczne na ark. 2:',ni)
    # ---- arkusz 3: przekrój przez wyprostowane ramię 1:2
    k=.5; q=dict(r.q0); q.update(j1=90,j2=0,j3=0,posuw=292); ra=[n for n in ruch if r.grupa[n] in('os_z','j1','j2','j3','posuw') and n!='wydruk_r']; sc=Scena(r,sh,q,ra); T=r.T(q); A=Arkusz(3,3,'Ramię i podajnik, przekrój przez osie','1:2'); W=lambda *a,**w:A.wym(*a,sk=k,**w)
    ax=r.J['j1']['axis'][0]; x0=q['os_x']+0.0; J=T['os_z']@np.array([*r.J['j1']['axis'][0],1]); xs,yJ,zJ=J[:3]; z0=zJ
    pud=cq.Workplane('XY').box(400,3000,3000,centered=(False,True,True)).translate((xs,300,zJ)).val().wrapped   # zostaje +x, patrzymy z -x
    pud=cq.Workplane('XY').box(400,3000,3000,centered=(False,True,True)).translate((xs-400,300,zJ)).val().wrapped # zostaje -x, patrzymy z +x
    pl=BRepBuilderAPI_MakeFace(gp_Pln(gp_Pnt(xs,0,0),gp_Dir(1,0,0)),-2000,2000,-2000,2000).Face()
    pol=[];cie=[]
    for n in ra:
        for s_ in sc.ksztalty(n):
            bb=cq.Shape.cast(s_).BoundingBox()
            if bb.xmin>=xs-1e-3: continue
            if bb.xmax<=xs+1e-3: pol.append(s_); continue
            if n.startswith(('silnik','przekl','loz','wozek_u')) and False: continue
            pol.append(BRepAlgoAPI_Common(s_,pud).Shape()); cie.append((n,cq.Shape.cast(BRepAlgoAPI_Common(s_,pl).Shape())))
    f=A.widok(hlr(pol,'prawy',.25),(110,440),k,(yJ,zJ))
    for i,(n,c) in enumerate(cie):
        for fa in c.Faces():
            obr=[[ (p.y,p.z) for p in (w.positionAt(t) for t in np.linspace(0,1,1+max(8,int(w.Length()/2)),endpoint=True))] if any(e.geomType()!='LINE' for e in w.Edges()) else [(v.X*0+v.Y,v.Z) for v in w.Vertices()] for w in [fa.outerWire()]+fa.innerWires()]
            poly=[]
            for w in [fa.outerWire()]+fa.innerWires():
                P=[]
                for e in cq.Wire.assembleEdges(w.Edges()).Edges() if False else sortw(w): P+=e
                poly.append([f(y,z) for y,z in P])
            if len(poly[0])<3: continue
            for o in poly: A.m.add_lwpolyline(o,close=True,dxfattribs={'layer':'PRZEKROJ'})
            h=A.m.add_hatch(dxfattribs={'layer':'KRESKOWANIE'}); h.set_pattern_fill('ANSI31',scale=.45+.12*(i%3),angle=(0,90,45)[i%3])
            for o in poly: h.paths.add_polyline_path(o,is_closed=True)
    A.t((330,560),'A-A: przekrój w płaszczyźnie osi J1, J2, J3, ramię wyprostowane',5,TA.CENTER)
    ys=[yJ,yJ+320,yJ+640]
    for j,y in enumerate(ys,1): A.linia(f(y,zJ+(150 if j<3 else 150)),f(y,zJ-170),'OSIE'); A.t(f(y,zJ+155),f'J{j}',5,TA.CENTER)
    W(f(ys[0],zJ),f(ys[1],zJ),f(0,zJ+185)[1]); W(f(ys[1],zJ),f(ys[2],zJ),f(0,zJ+185)[1])
    W(f(ys[0]-80,zJ-90),f(ys[0],zJ-90),f(0,zJ-185)[1],txt='80'); W(f(ys[1]-130,zJ-60),f(ys[1],zJ-60),f(0,zJ-185)[1],txt='130,7'); W(f(ys[2]-150,zJ),f(ys[2],zJ),f(0,zJ-185)[1],txt='150,6')
    bz=r.bb('zabierak',T['posuw']); tl=r.bb('taca_l',T['j3']); W(f(ys[2],tl[0][2]),f(tl[1][1],tl[0][2]),f(0,tl[0][2]-75)[1])
    ar=r.bb('arkusz_r',T['posuw']); W(f(ys[2],ar[0][2]),f(ys[2],zJ),f(tl[1][1]+40,0)[0],90)
    fo=A.widok(hlr([x for n in ra if n!='x' for x in sc.ksztalty(n)],'gora',.3)and hlr([x for n in ra for x in obrot(sc,n,xs,yJ)],'gora',.3),(110,190),k,(0,0)); A.t((330,275),'Widok z góry',5,TA.CENTER)
    W(fo(0,-20),fo(320,-20),fo(0,-75)[1]); W(fo(320,-20),fo(640,-20),fo(0,-75)[1]); W(fo(tl[1][1]-yJ,-90),fo(tl[1][1]-yJ,90),fo(tl[1][1]-yJ+35,0)[0],90)
    v=widoczne_przekroj(cie,pol,f,poz); A.balony(v,30,f(ar[1][1]+40,0)[0],f(0,zJ-175)[1],f(0,zJ+150)[1])
    A.tabela(30,90,[(16,'c'),(90,'l'),(36,'c'),(36,'c'),(36,'c'),(100,'l')],[('Oś','Napęd','Przełożenie','Zakres','Moment obl.','Łożyska'),('J1','NEMA17 MK3 + EG17-G5 + HTD3M 20/90','22,5 : 1','−95° … 100°','34,4 Nm gnący','2 × 6806, wał Ø30/20'),('J2','NEMA17 MK3 + EG17-G5 + HTD3M 20/90','22,5 : 1','±150°','15,8 Nm gnący','2 × 6806, wał Ø30/20'),('J3','NEMA17 MK3 + GT2 16/80','5 : 1','±170°','3,4 Nm gnący','2 × 6804, wał Ø20/12'),('posuw','NEMA17 MK3 + GT2 16 z','32 mm/obr.','252 mm','15 N ciągu','MGN12H')],h=7)
    A.t((30,97),'Numery pozycji według tabeli na arkuszu 2',4)
    pdf.append(A.zapisz(kat)); print('ark. 3 pozycje:',sorted(v),'brak balonu w całym rysunku:',sorted({poz[n] for n in ruch if n in poz}-set(vis)-set(v)))
    subprocess.run(['pdfunite',*pdf,kat+'/rysunek_zlozeniowy.pdf'],check=True)
    for p in pdf: os.remove(p)
def sortw(w):
    """Punkty kolejnych krawędzi pętli we właściwej kolejności"""
    from OCP.BRepTools import BRepTools_WireExplorer; from OCP.TopAbs import TopAbs_REVERSED
    x=BRepTools_WireExplorer(w.wrapped); out=[]
    while x.More():
        e=cq.Edge(x.Current()); n=1 if e.geomType()=='LINE' else max(6,int(e.Length()/1.5)); P=[e.positionAt(t) for t in np.linspace(0,1,n+1)]
        P=[(p.y,p.z) for p in P]
        out.append(P); x.Next()
    # kierunek każdej krawędzi dobierany do sąsiada
    for i in range(len(out)):
        nx=out[(i+1)%len(out)]
        if min(math.dist(out[i][0],nx[0]),math.dist(out[i][0],nx[-1]))<min(math.dist(out[i][-1],nx[0]),math.dist(out[i][-1],nx[-1]))-1e-6: out[i]=out[i][::-1]
    return [o[:-1] if len(out)>1 else o[:-1] for o in out]
def obrot(sc,n,xs,yJ):
    """Ramię obrócone tak, żeby w widoku z góry biegło w prawo, początek w osi J1"""
    M=np.array([[0,1,0,-yJ],[-1,0,0,xs],[0,0,1,0],[0,0,0,1]],float); return [BRepBuilderAPI_Transform(s,trsf(M),True).Shape() for s in sc.ksztalty(n)]
def widoczne_przekroj(cie,pol,f,poz):
    """Balon na największym polu przekroju danej pozycji"""
    out={}
    for n,c in cie:
        if n not in poz: continue
        for fa in c.Faces():
            a=fa.Area(); b=fa.BoundingBox(); p=fa.Center(); pt=(p.y,p.z)
            if not fa.isInside(p) if hasattr(fa,'isInside') else False: pass
            w=cq.Workplane('YZ'); from OCP.BRepClass3d import BRepClass3d_SolidClassifier
            best=None
            for y in np.linspace(b.ymin,b.ymax,15)[1:-1]:
                for z in np.linspace(b.zmin,b.zmax,15)[1:-1]:
                    d=cq.Vertex.makeVertex(p.x,y,z).distance(fa)
                    if d<1e-4:
                        e=min(cq.Vertex.makeVertex(p.x,y,z).distance(w_) for w_ in [fa.outerWire()]+fa.innerWires())
                        if best is None or e>best[0]: best=(e,(y,z))
            if best and (poz[n] not in out or best[0]>out[poz[n]][0]): out[poz[n]]=(best[0],f(*best[1]))
    return {p:v[1] for p,v in out.items()}
if __name__=='__main__': main(*sys.argv[1:6])
