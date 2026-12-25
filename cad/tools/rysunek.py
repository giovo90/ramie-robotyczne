#!/usr/bin/env python3
"""Rysunek złożeniowy 2D: rysunek.py zlozenie.step built.json main.asm.txt pozycje.json KATALOG
Cztery arkusze A1 (DXF do edycji, PDF, SVG). Krawędzie liczy HLR z bryły STEP, numery pozycji są z BOM."""
import sys,json,math,os,datetime,subprocess
import numpy as np
from robot import Robot
from zloz import ik,ZR,STACJE,DRZWI
from cykl import wymiana,q as stan_q,theta
DRUK=[STACJE[k]['x'] for k in('mk4_1','mk4_2','x1','h2d')]; REGAL=[STACJE[k]['x'] for k in('regal','regal_h')]; POLKI=[STACJE[f'polka_{i}']['x'] for i in range(1,5)]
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
    """Przypisuje bryły STEP do nazw: porównuje obrys każdej spójnej części siatki z obrysem bryły (śruby jednej grupy to kilka brył)"""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; from scipy.optimize import linear_sum_assignment
    sol=cq.importers.importStep(step).solids().vals(); T=r.T(r.q0); cz=[]; C={}
    for n,k in r.body.items():
        P,I=r.shape[k]
        if k not in C:
            _,w=np.unique(np.round(P,3),axis=0,return_inverse=True); w=w.ravel(); J=w[I]; m=w.max()+1
            l=connected_components(coo_matrix((np.ones(2*len(J)),(np.r_[J[:,0],J[:,1]],np.r_[J[:,1],J[:,2]])),(m,m)),False)[1][w]; C[k]=[l==a for a in np.unique(l)] if n.startswith('zl_') else [np.ones(len(P),bool)]
        M=T[r.grupa[n]]@r.M0[n]; X=P@M[:3,:3].T+M[:3,3]; cz+=[(n,np.r_[X[a].min(0),X[a].max(0)]) for a in C[k]]
    B=np.array([(b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax) for b in(s.BoundingBox(0.05) for s in sol)]); A=np.array([a for _,a in cz])
    D=np.abs(B[:,None]-A[None]).max(2); w,k=linear_sum_assignment(np.minimum(D,50)); out={n:[] for n in r.body}; zle=0
    for a,b in zip(w,k): out[cz[b][0]].append(sol[a]); zle+=D[a,b]>3
    print('brył STEP',len(sol),'części siatki',len(cz),'niedopasowane',zle,[n for n in out if not out[n]]); return out
class Scena:
    def __init__(s,r,sh,q,nazwy):
        s.r=r; T=r.T(q); s.M={n:T[r.grupa[n]]@np.linalg.inv(r.T(r.q0)[r.grupa[n]]) for n in nazwy}; s.W={n:T[r.grupa[n]]@r.M0[n] for n in nazwy}; s.sh=sh; s.n=nazwy
    def ksztalty(s,n):
        t=trsf(s.M[n]); return [BRepBuilderAPI_Transform(x.wrapped,t,True).Shape() for x in s.sh[n]]
WID={'przod':((0,-1,0),(1,0,0)),'gora':((0,0,1),(1,0,0)),'lewy':((-1,0,0),(0,-1,0)),'prawy':((1,0,0),(0,1,0)),'tyl':((0,1,0),(-1,0,0))}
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
        s.t((x+4,y+41),'Robot SCARA na szynie: 2 × MK4, X1, H2D',5.5); s.t((x+4,y+30.5),tytul,4.5)
        s.t((x+4,y+17.5),f'Skala {skala}',4); s.t((x+99,y+17.5),f'Arkusz {nr} z {ile}, format A1',4)
        s.t((x+4,y+4.5),'Wymiary w mm, rzutowanie E',3.5); s.t((x+99,y+4.5),f'{datetime.date.today()}  wersja 6',3.5)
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
    st=dict(r.q0); st.update(stan_q(next(p for n,p,*_ in wymiana('mk4_2','polka_1','regal',1) if n.startswith('Zaciśnięcie'))))
    st_=('stale','d_x1','d_h2d'); ruch=[n for n in r.body if r.grupa[n] not in st_]; stale=[n for n in r.body if r.grupa[n] in st_]
    # ---- arkusz 1: układ ogólny 1:10
    k=.1; sc=Scena(r,sh,st,[n for n in r.body if not n.startswith(('wydruk_r','zl_'))]); al=[x for n in sc.n for x in sc.ksztalty(n)]; A=Arkusz(1,4,'Układ ogólny','1:10')
    f=A.widok(hlr(al,'przod',1.2),(300,345),k,(0,0)); g=A.widok(hlr(al,'gora',1.2),(300,190),k,(0,0)); b=A.widok(hlr(al,'lewy',1.2),(700,345),k,(0,0))
    for t,x,y in (('Widok z przodu',300,522),('Widok z góry',300,298),('Widok z lewej',662,522)): A.t((x,y),t,5,TA.CENTER)
    W=lambda *a,**q:A.wym(*a,sk=k,**q)
    PR=lambda F,u,v:A.m.add_lwpolyline([F(*u),F(v[0],u[1]),F(*v),F(u[0],v[1])],close=True,dxfattribs={'layer':'CIENKIE'})      # istniejący blat, linią cienką
    PR(f,(-2600,858),(2600,890)); PR(g,(-2600,0),(2600,900)); PR(b,(-900,858),(0,890))
    W(f(-2600,0),f(2600,0),334); W(f(2600,0),f(2600,890),572,90); W(f(2600,858),f(2600,890),582,90,txt='32')
    X=st['os_x']; zz=r.bb('profil_kp',np.eye(4)); W(b(125,zz[0][2]),b(125,zz[1][2]),b(480,0)[0],90); W(b(125,0),b(125,zz[0][2]),b(480,0)[0],90)
    W(g(-2500,30),g(2500,30),g(0,-520)[1],txt='szyny HGR15: 5000')
    W(g(2600,0),g(2600,900),588,90)
    for k_ in('mk4_1','mk4_2','x1','h2d','regal','regal_h','polka_4'): s_=STACJE[k_]; dx=dict(regal=-155,regal_h=205).get(k_,-(s_['ark']=='h2d')*40-150); W(g(s_['x']+dx,0),g(s_['x']+dx,s_['y']),g(s_['x']+dx,0)[0],90)
    p=[-2600]+DRUK+REGAL+POLKI
    for u,v in zip(p,p[1:]): W(g(u,900),g(v,900),g(0,1010)[1])
    # zakres pionowy
    L=b(-420,0)[0]
    for z,t in ((ZR+400,'+400'),(ZR,'0'),(ZR-400,'-400')): A.linia((b(330,0)[0]-60,b(0,z)[1]),(b(-330,0)[0]+66,b(0,z)[1]),'OSIE'); A.t((b(330,0)[0]-62,b(0,z)[1]-1.5),t,3.5,TA.RIGHT)
    W((b(330,0)[0]-52,b(0,ZR)[1]),(b(330,0)[0]-52,b(0,ZR+400)[1]),b(330,0)[0]-52,90); W((b(330,0)[0]-52,b(0,ZR-400)[1]),(b(330,0)[0]-52,b(0,ZR)[1]),b(330,0)[0]-52,90)
    W(b(0,0),b(-900,0),330); W(b(0,0),b(-80,0),338,txt='80')
    A.tabela(30,130,[(50,'l'),(158,'l')],[('Dane',''),('Skok X','4630, limity −2480 … 2150'),('Skok Z','812 (−400 … +412 od środka blatu)'),('Ramię','L1 = L2 = 320'),('Zasięg','600 w głąb stołu, 200 przed krawędź'),('Udźwig','1 kg wydruku + płyta (H2D razem 1,48 kg)'),('Drukarki','przód obudowy 80 od krawędzi blatu'),('Spód płyty nad blatem',f"MK4 88, X1 {STACJE['x1']['T']-890:g}, H2D {STACJE['h2d']['T']-890:g}, półki 88, regały 75 i 95"),('Zawiasy drzwi, x',f"X1 {DRZWI['x1']['x']} (R 360), H2D {DRZWI['h2d']['x']} (R 420), do zmierzenia".replace('-','−')),('Napędy','X: NEMA23, reszta: 5 × NEMA17 z MK3, szczęki: serwo'),('Masa jezdna','26,3 kg bez ładunku'),('Wydruk','do 180 mm na MK4 i X1, H2D sprawdzone do 200 w pełnym cyklu')])
    A.tabela(250,130,[(12,'c'),(100,'l'),(14,'c')],[('Poz.','Nazwa','Szt.')]+[(p,B[p]['nazwa'],B[p]['szt']) for p in (1,2,19,20,21,82,83,86,87,92,93,94,95,96,97,98,99)])
    S1=Scena(r,sh,st,stale); wd=widoczne(S1,'gora',{n:p for n,p in poz.items() if p in(1,2,82,92,93,95,96,97,98)},4); wp=widoczne(S1,'przod',{n:p for n,p in poz.items() if p in(19,20,21,86,87,94,99)},4)
    A.balony({p:g(*v[1]) for p,v in wd.items()},24,604,150,280); A.balony({p:f(*v[1]) for p,v in wp.items()},24,604,370,440); pdf.append(A.zapisz(kat))
    # ---- arkusz 2: robot 1:5
    k=.2; ro=[n for n in ruch if n not in('wydruk_r','arkusz_r','zaczep_r')]; XS=-230; q=dict(r.q0); sc=Scena(r,sh,q,ro); al=[x for n in ro for x in sc.ksztalty(n)]; X=q['os_x']; A=Arkusz(2,4,'Robot, pozycja przejazdu','1:5')
    W=lambda *a,**w:A.wym(*a,sk=k,**w); T_=890
    pr=(150,390); lw=(405,390); go=(150,165)
    f=A.widok(hlr(al,'przod'),pr,k,(X+XS,T_)); b=A.widok(hlr(al,'lewy'),lw,k,(0,T_)); g=A.widok(hlr(al,'gora'),go,k,(X+XS,-150))
    for c,F,o in (('przod',f,(X+XS-500,X+XS+520)),('lewy',b,(-330,330))):
        for z in (858,890): A.linia(F(o[0],z),F(o[1],z),'CIENKIE')
    A.linia(g(X+XS-500,0),g(X+XS+520,0),'CIENKIE'); A.t(g(X+XS-60,8),'krawędź blatu',3)
    for t,x,y in (('Widok z przodu',150,556),('Widok z lewej',405,556),('Widok z góry',150,262)): A.t((x,y),t,5,TA.CENTER)
    ALL={n:r.bb(n,r.T(q)[r.grupa[n]]) for n in ro}; lo=np.min([v[0] for v in ALL.values()],0); hi=np.max([v[1] for v in ALL.values()],0)
    W(b(-300,lo[2]),b(-300,hi[2]),b(-345,0)[0],90); W(f(ALL['wozek_g1'][0][0]+30.7,900),f(ALL['wozek_g2'][0][0]+30.7,900),f(0,1420)[1],txt='200')
    W(b(-30,890),b(125,890),f(0,280)[1],txt='155')
    W(b(-30,858),b(-30,890),b(-250,0)[0],90,txt='32')
    vis={}
    for w,F,xl,xr,y0,y1 in (('przod',f,38,262,275,545),('lewy',b,300,498,275,545),('gora',g,38,262,45,255)):
        for p,v in widoczne(sc,w,poz).items(): vis.setdefault(p,[]).append((v[0],w,F(*v[1])))
    wyb={}; 
    for p,l in vis.items():
        s_=max(l); wyb.setdefault(s_[1],{})[p]=s_[2]
    A.balony(wyb.get('przod',{}),38,268,285,545); A.balony(wyb.get('lewy',{}),312,498,285,545); A.balony(wyb.get('gora',{}),38,268,35,255)
    ni=sorted({poz[n] for n in ro if n in poz}-set(vis)); poz2=[p for p in sorted({poz[n] for n in ro if n in poz})]
    A.tabela(520,580,[(12,'c'),(106,'l'),(12,'c'),(24,'c'),(147,'l')],[('Poz.','Nazwa','Szt.','Źródło','Specyfikacja')]+[(p,B[p]['nazwa'],B[p]['szt'],B[p]['zrodlo'],B[p]['spec'][:62]) for p in poz2],h=min(7.6,505/(len(poz2)+1)))
    A.t((300,60),'Pozycje '+', '.join(map(str,ni))+': patrz arkusz 3 i 4' if ni else '',3.5); A.t((300,53),'Śruby, przewody i elektronika: od poz. 101 w bom.xlsx',3.5); pdf.append(A.zapisz(kat)); print('niewidoczne na ark. 2:',ni)
    # ---- arkusz 3: przekrój przez wyprostowane ramię 1:2
    k=.5; q=dict(r.q0); q.update(j1=90,j2=0,j3=0,posuw=40,pochylenie=0,szczeki=0,plyta=0); ra=[n for n in ruch if r.grupa[n] in('os_z','j1','j2','j3','pochylenie','posuw','szczeki','plyta') and n!='wydruk_r']; sc=Scena(r,sh,q,ra); T=r.T(q); A=Arkusz(3,4,'Ramię i chwytak, przekrój przez osie','1:2'); W=lambda *a,**w:A.wym(*a,sk=k,**w)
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
    tl=r.bb('taca_l',T[r.grupa['taca_l']]); W(f(ys[2],tl[0][2]),f(tl[1][1],tl[0][2]),f(0,tl[0][2]-75)[1])
    ar=r.bb('arkusz_r',T[r.grupa['arkusz_r']]); W(f(ys[2],ar[0][2]),f(ys[2],zJ),f(max(tl[1][1],ar[1][1])+15,0)[0],90)
    fo=A.widok(hlr([x for n in ra if n!='x' for x in sc.ksztalty(n)],'gora',.3)and hlr([x for n in ra for x in obrot(sc,n,xs,yJ)],'gora',.3),(110,212),k,(0,0)); A.t((330,297),'Widok z góry',5,TA.CENTER)
    W(fo(0,-20),fo(320,-20),fo(0,-75)[1]); W(fo(320,-20),fo(640,-20),fo(0,-75)[1]); W(fo(tl[1][1]-yJ,-90),fo(tl[1][1]-yJ,90),fo(tl[1][1]-yJ+35,0)[0],90)
    v=widoczne_przekroj(cie,pol,f,poz); A.balony(v,30,f(max(ar[1][1],tl[1][1])+60,0)[0],f(0,zJ-175)[1],f(0,zJ+150)[1])
    A.tabela(30,90,[(26,'c'),(90,'l'),(48,'c'),(32,'c'),(54,'c'),(90,'l')],[('Oś','Napęd','Przełożenie','Zakres','Moment obl.','Łożyska'),('J1','NEMA17 MK3 + EG17-G5 + HTD3M 20/90','22,5 : 1','75° … 285°','46,4 Nm gnący','2 × 6806 co 90, wał Ø32/30'),('J2','NEMA17 MK3 + EG17-G5 + HTD3M 20/90','22,5 : 1','±150°','22,8 Nm gnący','2 × 6806 co 35, wał Ø32/30'),('J3','NEMA17 MK3 + GT2 16/80','5 : 1','±170°','8,5 Nm gnący','2 × 6804 co 35, wał Ø22/20'),('posuw','NEMA17 MK3 + EG17-G5 + GT2 20 z','8 mm/obr.','252 mm','130 N przy prostowaniu','MGN12H'),('pochylenie','popychacz posuwu i śruba oporowa','posuw 40 … 55,8 mm','0° … 15°','10,0 Nm','oś Ø10, 2 tulejki 10/12')],h=7)
    A.t((30,97),'Numery pozycji według tabeli na arkuszu 2',4)
    pdf.append(A.zapisz(kat)); print('ark. 3 pozycje:',sorted(v),'brak balonu w całym rysunku:',sorted({poz[n] for n in ruch if n in poz}-set(vis)-set(v)))
    arkusz4(r,sh,poz,B,ruch,kat,pdf)
    subprocess.run(['pdfunite',*pdf,kat+'/rysunek_zlozeniowy.pdf'],check=True)
    for p in pdf: os.remove(p)
def arkusz4(r,sh,poz,B,ruch,kat,pdf):
    """Chwytak z boku w trzech położeniach posuwu i z przodu, 1:2"""
    k=.5; A=Arkusz(4,4,'Chwytak: prostowanie na końcu posuwu','1:2'); W=lambda *a,**w:A.wym(*a,sk=k,**w); q0=dict(r.q0); q0.update(j1=90,j2=0,j3=0,szczeki=0,plyta=0)
    N=[n for n in ruch if r.grupa[n] in('j3','pochylenie','posuw','szczeki','plyta') and n!='wydruk_r']; vis={}; uz=set()
    def poza(u,p0,opis,wid='lewy',bal=None):
        q=dict(q0,posuw=u,pochylenie=theta(u)); T=r.T(q); sc=Scena(r,sh,q,N); W_=T['pochylenie']@r.M0['os_poch']; o=rzut(np.array([W_[:3,3]]),wid)[0]
        F=A.widok(hlr([x for n in N for x in sc.ksztalty(n)],wid,.2),p0,k,(o[0],o[1])); A.t((p0[0]-(75 if wid=='lewy' else 0),p0[1]+88),opis,5,TA.CENTER)
        if bal:
            v={p:F(*w[1]) for p,w in widoczne(sc,wid,{n:p for n,p in poz.items() if p not in uz},1.).items() if w[0]>1.5}; uz.update(v); A.balony(v,*bal)
        return F,o,T
    F,o,T=poza(40,(255,470),'Posuw 40 mm: płyta w poziomie',bal=(28,330,385,545))
    A.linia(F(o[0]-260,o[1]),F(o[0]+60,o[1]),'OSIE')
    F,o,T=poza(292,(640,470),'Posuw od 56 do 292 mm: pochylenie 15° na śrubach',bal=(372,725,385,545))
    a=math.radians(15); A.linia(F(o[0],o[1]),F(o[0]-330,o[1]),'OSIE'); A.linia(F(o[0],o[1]),F(o[0]-330*math.cos(a),o[1]-330*math.sin(a)),'OSIE'); A.t((F(o[0]-300,o[1]-38)[0]-14,F(0,o[1]-38)[1]),'15°',5)
    F,o,T=poza(48,(255,270),f'Posuw 48 mm: pochylenie {theta(48):.1f}°, popychacz na śrubie'.replace('.',','))
    F,o,T=poza(40,(480,270),'Widok od strony płyty','tyl',bal=(395,565,190,350))
    A.tabela(30,150,[(38,'c'),(38,'c')],[('Posuw [mm]','Pochylenie')]+[(u,f'{theta(u):.1f}°'.replace('.',',')) for u in(40,42,44,46,48,50,52,54,56,292)],h=7)
    for i,t in enumerate(('Szczęki wysunięte: chwytak leży na dwóch śrubach w widłach, 15° w dół. Kąt ustawia się tymi śrubami, 1 obrót = 1,1°.','Ostatnie 16 mm cofania: popychacz pod nośnikiem szczęk dochodzi do śruby prostowania w lewym policzku i podnosi tacę do poziomu.','Poziom ustawia śruba prostowania, 1 obrót = 0,9°. Dwie krańcówki na widłach potwierdzają 0° i 15°.','Kierunek odwrotny przy odkładaniu. Oś pochylenia Ø10 leży 35 mm za osią J3.','Szczęki zamykają sprężyny, otwiera serwo. Bez zasilania płyta zostaje w szczękach.')): A.t((130,140-i*8),t,3.8)
    uz|={p for p in uz}; A.tabela(600,340,[(12,'c'),(100,'l'),(14,'c')],[('Poz.','Nazwa','Szt.')]+[(p,B[p]['nazwa'],B[p]['szt']) for p in sorted(uz)],h=6.4)
    pdf.append(A.zapisz(kat)); print('ark. 4 pozycje:',sorted(uz))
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
