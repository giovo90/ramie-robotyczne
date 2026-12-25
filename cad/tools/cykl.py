"""Trajektorie robota. Stan: x bazy, T wysokość spodu płyty, (wx, wy) przegub J3 względem bazy, phi kierunek tacy,
u posuw, k kąt otwarcia szczęk, dx i dh kąt drzwi X1 i H2D."""
import math
from zloz import *
from pochylenie import *
IN,OUT=40,292; ROZ=14.5      # posuw schowany i wysunięty, kąt otwarcia szczęk
DOL=3.0                      # tyle niżej szczęka dolna wjeżdża pod zaczep
SPOCZ=dict(dx=0.,dh=0.)
def S(x,T,u=IN,wy=PLYTY['mk4'][3],wx=WX,phi=90,k=0.,dx=0.,dh=0.,e=-1,psi=0.): return dict(x=x,T=T,u=u,wx=wx,wy=wy,phi=phi,k=k,dx=dx,dh=dh,e=e,psi=psi)
def q(s):
    a=ik(s['wx'],s['wy'],s['phi'],s['e']); return dict(os_x=s['x'],os_z=s['T']-ZR,j1=a[0],j2=a[1],j3=(a[2]+180)%360-180,posuw=s['u'],pochylenie=theta(s['u']),plyta=s['psi'],szczeki=s['k'],d_x1=s['dx'],d_h2d=s['dh'])
def cof(st): return PLYTY[st['ark']][2:]     # (wx, wy) w przejeździe z płytą
TS=0.35                      # czas odcinka toru liczonego punktami
ZTR=HB+135                   # przejazd: taca nad stołami MK4 i półkami
def kz(psi): return 0. if psi<=0 else math.degrees(math.asin(19*math.sin(math.radians(psi))/32.5))+.5   # otwarcie szczęk, gdy płyta jeszcze nie leży równo z gumą
def tor_plyty(st,T,L,X,wx,nachyl,typ=None,**D):
    """Punkty od otwartych szczęk przed płytą do płyty poziomo na tacy. T: wysokość przodu płyty, nachyl: spadek podpory (stół 0, regał 15).
    Zwraca (opis pobierania, opis odkładania, stan, czas, czy płyta w szczękach)"""
    b=X-wx; r=math.radians; tr=lambda f:(st['y']+L*math.cos(r(f)),T-L*math.sin(r(f)))   # tylna krawędź płyty na podporze
    yr0,zr0=tr(nachyl)
    def stan(yr,zr,f,u,k=None,dT=0.,dy=0.):
        """Stan robota dla płyty o tylnej krawędzi (yr, zr) i pochyleniu f"""
        c,s_=math.cos(r(f)),math.sin(r(f)); yf,zf=yr-L*c,zr+L*s_; g=(yf-20.5*c+.5*s_,zf+20.5*s_+.5*c); o=baza((u+21.5,.5),theta(u)); psi=max(0.,theta(u)-f)
        return S(b,g[1]-o[1]+dT,u=u,wy=g[0]-o[0]+dy,wx=wx,k=kz(psi) if k is None else k,psi=psi,**D)
    w=[('Pochylenie i wysunięcie szczęk','Cofnięcie szczęk',stan(yr0,zr0,nachyl,OUT,ROZ,-DOL,-45.),2.5,0),('Szczęki na zaczep','Wyjazd spod zaczepu',stan(yr0,zr0,nachyl,OUT,ROZ,-DOL),.8,0),
       ('Dolne szczęki pod zaczep','Zejście pod zaczep',stan(yr0,zr0,nachyl,OUT,ROZ),.4,0),('Zaciśnięcie szczęk','Otwarcie szczęk',stan(yr0,zr0,nachyl,OUT),.5,0)]
    if nachyl==0:
        for i in range(1,7): w.append(('Odrywanie przodu płyty','Opuszczenie przodu płyty',stan(yr0,zr0,KMAX*i/6,OUT),TS,1))
        zl=14. if L<300 else 21.; A=[(OUT+(U1-OUT)*i/4) for i in range(1,5)]; J=w[-1][2]['wy']
        def przy(u,zr,f,c=0.):     # tylna krawędź z warunku na położenie J3, c = cofnięcie ramienia
            y=stan(0.,zr,f,u)['wy']; return stan(J-c-y,zr,f,u)
        c0=max(0.,J-PLYTY[st['ark']][3] if typ is None else J-PLYTY[typ][3])      # razem z posuwem cofa się ramię; prostowanie dopiero przed drukarką
        w.append(('Uniesienie płyty','Postawienie tylnej krawędzi',przy(OUT,zr0+zl,KMAX),.5,1))      # najpierw w górę, żeby tylna krawędź nie szorowała po stole przy ugiętym ramieniu
        for i,u in enumerate(A): w.append(('Ściąganie pochylonej płyty','Wsuwanie pochylonej płyty',przy(u,zr0+zl,KMAX,c0*(i+1)/4),.6,1))
        zk=max(12.,ZTR-T)
        for i in range(1,9):
            u=U1+(IN-U1)*i/8; w.append(('Prostowanie do poziomu','Pochylanie płyty',przy(u,zr0+zl+(zk-zl)*i/8,theta(u),c0),TS/2,1))
    else:
        w.append(('Wyjazd z regału','Wjazd do regału',stan(yr0,zr0,nachyl,U1),2.,1)); a=w[-1][2]; d=(U1-OUT)
        for i in range(4):  # po prostej wzdłuż rowka
            u=OUT+d*(i+1)/4; w.insert(-1,('Wyjazd z regału','Wjazd do regału',stan(yr0-(OUT-u)*math.cos(r(nachyl)),zr0+(OUT-u)*math.sin(r(nachyl)),nachyl,u),.5,1))
        w.pop(); s0=L-(OUT-U1)+12
        for i in range(1,4): m=(OUT-U1)+s0*i/3; w.append(('Wyjazd z regału','Wjazd do regału',stan(yr0-m*math.cos(r(nachyl)),zr0+m*math.sin(r(nachyl)),nachyl,U1),.6,1))
        a=dict(w[-1][2]); a['wy']=min(a['wy'],PLYTY[typ or st['ark']][3]); w.append(('Wycofanie pochylonej płyty','Wjazd pochylonej płyty',a,.4,1))
        for i in range(1,9): w.append(('Prostowanie do poziomu','Pochylanie płyty',dict(a,u=U1+(IN-U1)*i/8),TS,1))
    return w
def pobierz(n,opis,co,poz=0,typ=None,**D):
    st=STACJE[n]; cx,cy=PLYTY[typ or st['ark']][2:]; X=st['x']; reg=n.startswith('regal'); L=PLYTY[typ or st['ark']][1]
    w=tor_plyty(st,st['T']+PODZ*poz,L,X,WX,15. if reg else 0.,typ,**D); s0=w[0][2]
    out=[(f'Dojazd: {opis}',dict(s0,u=IN,wy=min(s0['wy'],cy)),2.5,None)]+[(a,s,t,co if c else None) for a,_,s,t,c in w]
    e=w[-1][2]; out.append(('Cofnięcie do przejazdu',dict(e,x=X-cx,wx=cx,wy=cy,T=min(max(e['T'],ZTR),ZR+400.)),.8,co)); return out
def odloz(n,opis,co,poz=0,typ=None,**D):
    st=STACJE[n]; t=typ or st['ark']; cx,cy=PLYTY[t][2:]; X=st['x']; w=tor_plyty(st,st['T']+PODZ*poz,PLYTY[t][1],X,WX,0.,t,**D)[::-1]; e=w[0][2]
    out=[(f'Przejazd: {opis}',dict(e,x=X-cx,wx=cx,wy=cy),4.,co),('Dosunięcie przed stół',e,.8,co)]
    for (_,na,_,t0,c),(_,_,s,_,_) in zip(w,w[1:]): out.append((na,s,t0,co if c else None))
    s0=w[-1][2]; return out+[('Schowanie szczęk',dict(s0,u=IN,wy=min(s0['wy'],cy)),2.,None)]
HAK=(-16+348-4,-90.)         # hak prawego zęba względem osi J3
UCHO=(14.0,16.0)             # otwór ucha: poza krawędź drzwi, przed szybę (lico 5 mm przed zawiasem)
KAT=95.0
def przy_uchu(n,al,T,phi=None,dx=0.,**k):
    """Stan robota z hakiem w osi ucha przy kącie drzwi al. Taca obraca się przeciwnie do drzwi, żeby na końcu sięgać do ucha sprzed wolnej krawędzi"""
    d=DRZWI[n]; r,v=d['R']+UCHO[0],5+UCHO[1]; c,s_=math.cos(math.radians(al)),math.sin(math.radians(al))
    hx,hy=d['x']+r*c-v*s_, d['y']-r*s_-v*c
    phi=90+al if phi is None else phi; f=math.radians(phi); jx=hx-(HAK[0]*math.cos(f)-HAK[1]*math.sin(f)); jy=hy-(HAK[0]*math.sin(f)+HAK[1]*math.cos(f))
    dd=dict(dx=0.,dh=0.); dd.update({('dx' if n=='x1' else 'dh'):al}); dd.update(k)
    wx=-min(-WX,math.sqrt(600.**2-(jy-J1Y)**2)); return S(jx-wx+dx,T,wx=wx,wy=jy,phi=phi,**dd)     # baza podjeżdża bliżej, gdy ramię sięga daleko przed stół
def przed(n,**k):
    """Postój przed drukarką na wysokości ucha"""
    st=STACJE[n]; return S(st['x']-WX,DRZWI[n]['ucho']+53,wy=cof(st)[1],**k)
def drzwi(n,otworz=True,**k):
    """Pełny ruch drzwi jednym chwytem: hak wchodzi w ucho od góry, ramię prowadzi drzwi po łuku, hak wychodzi do góry"""
    T=DRZWI[n]['ucho']+28; G=T+25; nz='X1' if n=='x1' else 'H2D'; kl='dx' if n=='x1' else 'dh'
    c=lambda al,T_,**kk:przy_uchu(n,al,T_,**{**k,**kk}); op='Otwieranie drzwi '+nz if otworz else 'Zamykanie drzwi '+nz
    o=c(KAT,G,dx=70.); y0=min(o['wy'],cof(STACJE[n])[1])
    out=[('Postój przed drzwiami '+nz,przed(n,**{**k,kl:0.}),2.5,None),('Hak nad ucho',c(0.,G),1.5,None),('Hak w ucho',c(0.,T),.6,None)]
    out+=[(op,c(KAT*i/16,T),.3,None) for i in range(1,17)]+[('Hak z ucha',c(KAT,G),.6,None),('Odjazd od drzwi',o,.6,None),
      ('Obrót tacy przed drukarkę',dict(o,phi=90.,wy=y0),1.5,None),('Ramię przed drukarkę',przed(n,**{**k,kl:KAT}),1.,None)]
    if otworz: return out
    z=out[::-1]; w=[(z[0][0],)+z[0][1:]]   # ten sam tor od końca; czas i opis dotyczą dojścia do punktu
    zam={'Hak w ucho':'Hak z ucha','Hak z ucha':'Hak w ucho','Hak nad ucho':'Odjazd od drzwi','Odjazd od drzwi':'Hak nad ucho','Ramię przed drukarkę':'Dojazd do otwartych drzwi','Obrót tacy przed drukarkę':'Obrót tacy do drzwi'}
    for a,b in zip(z,z[1:]): w.append((zam.get(a[0],a[0]),b[1],a[2],None))
    return w
def wymiana(dr='mk4_2',po='polka_1',re='regal',poz=1):
    """Pełna wymiana: (drzwi,) brudna płyta na półkę, czysta z regału, (drzwi)"""
    st=STACJE[dr]; D={}; k=[]; typ=st['ark']; nz={'mk4_1':'MK4 nr 1','mk4_2':'MK4 nr 2','x1':'X1','h2d':'H2D'}[dr]
    if dr in DRZWI:
        k=drzwi(dr); D={'dx' if dr=='x1' else 'dh':KAT}
    else: k=[('Gotowość',S(st['x']-WX,ZTR,k=ROZ),0,None)]
    k+=pobierz(dr,nz,'brudny',**D)+odloz(po,po.replace('polka_','półka '),'brudny',typ=typ,**D)+pobierz(re,f'regał, poziom {poz+1}','czysty',poz=poz,typ=typ,**D)+odloz(dr,nz,'czysty',**D)
    if dr in DRZWI: k+=drzwi(dr,False)
    return k
PASS=dict(wx=-595,wy=-205,phi=180)          # taca wzdłuż stołu, cała przed krawędzią
def przejazd400(x=400):
    h=PLYTY['h2d']; P=lambda T:S(x,T,**PASS)
    return [('Taca nad blatem',S(x,ZTR,wy=h[3]),0,'brudny'),('Wyjazd na +400',S(x,ZR+400,wy=h[3]),4,'brudny'),('Odsunięcie od drukarek',S(x,ZR+400,wy=-395),.6,'brudny'),('Obrót tacy wzdłuż stołu',S(x,ZR+400,wy=-395,phi=180),2.4,'brudny'),('Ramię przed krawędź blatu',P(ZR+400),1.2,'brudny'),('Zjazd na -400',P(ZR-400),7,'brudny'),('Powrót na +400',P(ZR+400),7,'brudny')]
def droga(kroki,n,laczny=False):
    """Kolejne położenia osi między krokami; n = liczba podziałów kroku albo funkcja czasu"""
    f=lambda s:q(s) if 'phi' in s else s
    for (na,a,*_),(nb,b,t,co) in zip(kroki,kroki[1:]):
        m=n(t) if callable(n) else n
        if 'phi' not in a or 'phi' not in b or a['e']!=b['e']: a,b=f(a),f(b)     # zmiana strony łokcia: ruch w przegubach, przez wyprostowane ramię
        for i in range(1,m+1):
            s=i/m; s=s*s*(3-2*s); yield nb,co,s,f({k:a[k]+(b[k]-a[k])*s for k in a})
