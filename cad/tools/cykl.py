"""Trajektorie robota. Stan: x bazy, T wysokość spodu płyty, (wx, wy) przegub J3 względem bazy, phi kierunek tacy,
u posuw, k kąt otwarcia szczęk, dx i dh kąt drzwi X1 i H2D."""
import math,os,json
from zloz import *
from pochylenie import *
IN,OUT=40,292; ROZ=14.5      # posuw schowany i wysunięty, kąt otwarcia szczęk
DOL=3.0                      # tyle niżej szczęka dolna wjeżdża pod zaczep
SPOCZ=dict(dx=0.,dh=0.)
def S(x,T,u=IN,wy=PLYTY['mk4'][3],wx=WX,phi=90,k=0.,dx=0.,dh=0.,e=1,psi=0.): return dict(x=x,T=T,u=u,wx=wx,wy=wy,phi=phi,k=k,dx=dx,dh=dh,e=e,psi=psi)
def q(s):
    a=ik(s['wx'],s['wy'],s['phi'],s['e']); return dict(os_x=s['x'],os_z=s['T']-ZR,j1=a[0],j2=a[1],j3=(a[2]+180)%360-180,posuw=s['u'],pochylenie=theta(s['u']),plyta=s['psi'],szczeki=s['k'],d_x1=s['dx'],d_h2d=s['dh'])
def cof(st): return PLYTY[st['ark']][2:]     # (wx, wy) w przejeździe z płytą
PROSTO=-60.                  # H2D: do tego wy ramię cofa się prosto, dalej składa się w bok
TS=0.35                      # czas odcinka toru liczonego punktami
ZTR=HB+135                   # przy poziomym chwytaku nad blatem: krzywka sięga 118 mm pod płytę
def kz(psi): return 0. if psi<=0 else math.degrees(math.asin(19*math.sin(math.radians(psi))/32.5))+.5   # otwarcie szczęk, gdy płyta jeszcze nie leży równo z gumą
def tor_plyty(st,T,L,X,wx,nachyl,**D):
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
        zl=8.; A=[(OUT+(U1-OUT)*i/4) for i in range(1,5)]; J=w[-1][2]['wy']
        def przy(u,zr,f,c=0.):     # tylna krawędź z warunku na położenie J3, c = cofnięcie ramienia
            y=stan(0.,zr,f,u)['wy']; return stan(J-c-y,zr,f,u)
        for i,u in enumerate(A): w.append(('Ściąganie pochylonej płyty','Wsuwanie pochylonej płyty',przy(u,zr0+zl*min(1,(i+1)/2),KMAX),.5,1))
        zk=max(12.,ZTR-T)
        for i in range(1,9):
            u=U1+(IN-U1)*i/8; w.append(('Prostowanie do poziomu','Pochylanie płyty',przy(u,zr0+zl+(zk-zl)*min(1.,i/6),theta(u),45.*min(1.,i/4)),TS,1))   # cofnięcie, bo belka prostuje się przed stołem
    else:
        w.append(('Wyjazd z regału','Wjazd do regału',stan(yr0,zr0,nachyl,U1),2.,1)); a=w[-1][2]; d=(U1-OUT)
        for i in range(4):  # po prostej wzdłuż rowka
            u=OUT+d*(i+1)/4; w.insert(-1,('Wyjazd z regału','Wjazd do regału',stan(yr0-(OUT-u)*math.cos(r(nachyl)),zr0+(OUT-u)*math.sin(r(nachyl)),nachyl,u),.5,1))
        w.pop(); s0=L-(OUT-U1)+12
        for i in range(1,4): m=(OUT-U1)+s0*i/3; w.append(('Wyjazd z regału','Wjazd do regału',stan(yr0-m*math.cos(r(nachyl)),zr0+m*math.sin(r(nachyl)),nachyl,U1),.6,1))
        a=w[-1][2]
        for i in range(1,9): w.append(('Prostowanie do poziomu','Pochylanie płyty',dict(a,u=U1+(IN-U1)*i/8),TS,1))
    return w
def pobierz(n,opis,co,poz=0,typ=None,**D):
    st=STACJE[n]; cx,cy=PLYTY[typ or st['ark']][2:]; X=st['x']; reg=n.startswith('regal'); wx=175. if reg else WX; L=PLYTY[typ or st['ark']][1]
    w=tor_plyty(st,st['T']+PODZ*poz,L,X,wx,15. if reg else 0.,**D); s0=w[0][2]
    out=[(f'Dojazd: {opis}',dict(s0,u=IN,wy=min(s0['wy'],-20.)),2.5,None)]+[(a,s,t,co if c else None) for a,_,s,t,c in w]
    e=w[-1][2]; cp=max(cy,PROSTO); Tk=max(e['T'],ZTR)
    if e['wy']>cp: out.append(('Wycofanie prosto',dict(e,wy=cp),2.,co))
    out.append(('Złożenie ramienia',dict(e,x=X-cx,wx=cx,wy=cy,T=min(Tk,ZR+400.)),.8,co)); return out
def odloz(n,opis,co,poz=0,typ=None,**D):
    st=STACJE[n]; t=typ or st['ark']; cx,cy=PLYTY[t][2:]; X=st['x']; w=tor_plyty(st,st['T']+PODZ*poz,PLYTY[t][1],X,WX,0.,**D)[::-1]; e=w[0][2]; cp=max(cy,PROSTO)
    out=[(f'Przejazd: {opis}',dict(e,x=X-cx,wx=cx,wy=cy),4.,co),('Wyprostowanie ramienia',dict(e,wy=min(cp,e['wy'])),.8,co),('Dosunięcie nad stół',e,1.5,co)]
    for (_,na,_,t0,c),(_,_,s,_,_) in zip(w,w[1:]): out.append((na,s,t0,co if c else None))
    s0=w[-1][2]; return out+[('Schowanie szczęk',dict(s0,u=IN,wy=min(s0['wy'],-20.)),2.,None)]
HAK=(-16+348-4,-90.)         # hak prawego zęba względem osi J3
UCHO=(14.0,16.0)             # otwór ucha: poza krawędź drzwi, przed szybę (lico 5 mm przed zawiasem)
KAT=95.0
def przy_uchu(n,al,T,phi=None,wx=None,**k):
    """Stan robota z hakiem w osi ucha przy kącie drzwi al"""
    d=DRZWI[n]; r,v=d['R']+UCHO[0],5+UCHO[1]; c,s_=math.cos(math.radians(al)),math.sin(math.radians(al))
    hx,hy=d['x']+r*c-v*s_, d['y']-r*s_-v*c
    phi=90+0.45*al if phi is None else phi; f=math.radians(phi); jx=hx-(HAK[0]*math.cos(f)-HAK[1]*math.sin(f)); jy=hy-(HAK[0]*math.sin(f)+HAK[1]*math.cos(f))
    if wx is None: wx=200.
    dd=dict(dx=0.,dh=0.); dd['dx' if n=='x1' else 'dh']=al; dd.update(k)
    return S(jx-wx,T,wx=wx,wy=jy,phi=phi,**{'e':-1,**dd})
# Drzwi idą w dwóch chwytach haka: pierwszy z bazą po lewej od J3, drugi z bazą po prawej, żeby po otwarciu robot stał przed komorą.
# Kąt przejścia, wx pierwszego chwytu, (phi, wx) drugiego. Przejazdy między chwytami (os_x, j1, j2, j3) znalazł tory_drzwi.py.
ETAPY={'x1':(80.,360.,(110.,-240.)),'h2d':(55.,400.,(90.,-300.))}
TORY=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/tory_drzwi.json')) if os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/tory_drzwi.json') else {}
def przed(n,**k):
    """Postój przed drukarką na wysokości ucha"""
    st=STACJE[n]; return S(st['x']-WX,DRZWI[n]['ucho']+53,wy=max(cof(st)[1],PROSTO),**k)
def drzwi(n,otworz=True,**k):
    """Pełny ruch drzwi: hak wchodzi w ucho od góry, ramię prowadzi drzwi po łuku, hak wychodzi do góry"""
    ka,w1,(p2,w2)=ETAPY[n]; T=DRZWI[n]['ucho']+28; G=T+25; nz='X1' if n=='x1' else 'H2D'; kl='dx' if n=='x1' else 'dh'; oz='d_'+n
    c1=lambda al,T_:przy_uchu(n,al,T_,phi=90.,wx=w1,**k); c2=lambda al,T_:przy_uchu(n,al,T_,phi=p2,wx=w2,**k)
    def tor(i,al):
        """Punkty pośrednie toru i jako położenia osi"""
        b=q(przed(n,**{**k,kl:al})); return [('Ustawianie ramienia przy drzwiach',dict(b,os_x=v[0],j1=v[1],j2=v[2],j3=v[3]),3. if len(TORY[f'{n}_{i}'])==2 else 1.4,None) for v in TORY.get(f'{n}_{i}',[])[1:]]   # ruch w przegubach, ostatni punkt = następny stan
    op='Otwieranie drzwi '+nz if otworz else 'Zamykanie drzwi '+nz
    A=[ka*i/10 for i in range(11)]; B=[ka+(KAT-ka)*i/6 for i in range(7)]
    out=[('Postój przed drzwiami '+nz,przed(n,**{**k,kl:0.}),2.5,None)]+tor(0,0.)+[('Hak nad ucho',c1(0.,G),.1,None),('Hak w ucho',c1(0.,T),.6,None)]
    out+=[(op,c1(a,T),.35,None) for a in A[1:]]+[('Hak z ucha',c1(ka,G),.6,None)]+tor(1,ka)+[('Przejście na drugą stronę drzwi',c2(ka,G),.1,None),('Hak w ucho',c2(ka,T),.6,None)]
    out+=[(op,c2(a,T),.35,None) for a in B[1:]]+[('Hak z ucha',c2(KAT,G),.6,None)]+tor(2,KAT)+[('Ramię przed drukarkę',przed(n,**{**k,kl:KAT}),.1,None)]
    out=[(out[i][0] or out[i+1][0],)+out[i][1:] for i in range(len(out)-1)]+out[-1:]
    if otworz: return out
    z=out[::-1]   # ten sam tor od końca; czas i opis dotyczą dojścia do punktu
    w=[(z[0][0],)+z[0][1:]]
    for a,b in zip(z,z[1:]):
        n0=a[0]; n0={'Hak w ucho':'Hak z ucha','Hak z ucha':'Hak w ucho','Hak nad ucho':'Odjazd od drzwi','Ramię przed drukarkę':'Hak nad ucho'}.get(n0,n0); w.append((n0,b[1],a[2],None))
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
PASS=dict(wx=600,wy=-195,phi=0)
def przejazd400(x=100):
    p=ik(600,-195,0); a=q(S(x,ZR+400,wx=170,wy=-96))
    P=lambda T:dict(a,os_x=x,os_z=T-ZR,j1=p[0],j2=p[1],j3=p[2],posuw=IN)
    return [('Taca nad blatem',q(S(x,ZTR,wx=170,wy=-96)),0,'brudny'),('Wyjazd na +400',a,4,'brudny'),('Obrót ramienia przed krawędź blatu',P(ZR+400),3,'brudny'),('Zjazd na -400',P(ZR-400),7,'brudny'),('Powrót na +400',P(ZR+400),7,'brudny')]
def droga(kroki,n,laczny=False):
    """Kolejne położenia osi między krokami; n = liczba podziałów kroku albo funkcja czasu"""
    f=lambda s:q(s) if 'phi' in s else s
    for (na,a,*_),(nb,b,t,co) in zip(kroki,kroki[1:]):
        m=n(t) if callable(n) else n
        if 'phi' not in a or 'phi' not in b or a['e']!=b['e']: a,b=f(a),f(b)     # zmiana strony łokcia: ruch w przegubach, przez wyprostowane ramię
        for i in range(1,m+1):
            s=i/m; s=s*s*(3-2*s); yield nb,co,s,f({k:a[k]+(b[k]-a[k])*s for k in a})
