#!/usr/bin/env python3
"""Ugięcie końca tacy: metoda obciążeń jednostkowych na podatnościach kątowych przegubów, profili, kolumny i blatu.
Te same wzory są w zakładce "Ugięcie" modelu. Niezależne sprawdzenie: ramka.py. Użycie: ugiecia.py [KATALOG_PROJEKTU] (z katalogiem zapisuje zakładkę)"""
import math,json,sys,os
import numpy as np
from zloz import ik
# Pełzanie: ciężar własny działa stale, więc wydruk pod nim jest KD razy miększy niż w obliczeniu sprężystym.
# Ładunek działa kilkadziesiąt sekund, więc liczy się sprężyście. (Do v5 mnożnik obejmował też ładunek i zawyżał jego wpływ)
KD=2.5
MES=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/podatnosci.json'))   # rad/Nmm z mes.py, 6 obrysów i 20 %
m_=lambda n,o='cy': MES[n][o]
E=69000.; LOZ=2e4           # N/mm sztywność promieniowa łożyska 6806/6804 (przyjęta)
KPAS=130.                   # N/mm na śrubie prostowania: pas GT2 9 mm z włóknem szklanym (EA 15 kN, dwa odcinki), wózek MGN12, popychacz (oszacowanie)
KB=2.7e-3; CB=2.2e-8        # blat: ugięcie krawędzi [mm/N] i obrót [rad/Nmm] z analizy sklejki 32 mm w v5
# przekroje z modelu: profil 20x40 rowek 6 i kolumna = dwa profile + dwie blachy 74x5
from shapely.geometry import box,Point,Polygon
from shapely import affinity as af,contains_xy
def prof():
    """Profil, bok 40 wzdłuż x"""
    s=box(-20,-10,20,10); R=Polygon([(-3.1,10.2),(3.1,10.2),(3.1,8.5),(5.75,8.5),(5.75,6.7),(3.4,3.8),(-3.4,3.8),(-5.75,6.7),(-5.75,8.5),(-3.1,8.5)])
    for x in(-10,10):
        for a in(0,180): s=s.difference(af.translate(af.rotate(R,a,origin=(0,0)),x,0))
    s=s.difference(af.translate(af.rotate(R,90,origin=(0,0)),-10,0)).difference(af.translate(af.rotate(R,270,origin=(0,0)),10,0))
    s=s.difference(Polygon([(-6,-3.2),(-2.6,-6.6),(2.6,-6.6),(6,-3.2),(6,3.2),(2.6,6.6),(-2.6,6.6),(-6,3.2)]))
    for x in(-10,10): s=s.difference(Point(x,0).buffer(2.5))
    return s
def mom(s,n=0.1):
    a,b,c,d=s.bounds; X,Y=np.meshgrid(np.arange(a+n/2,c,n),np.arange(b+n/2,d,n)); k=contains_xy(s,X,Y); return s.area,(k*Y*Y).sum()*n*n,(k*X*X).sum()*n*n
PA,PS,PM=mom(prof())        # pole, moment słabszy (bok 20) i mocniejszy (bok 40)
POSL=0.8                    # blachy skręcane co 90 mm: część sztywności ginie na poślizgu połączeń
Bl=74*5
A=2*PA+2*Bl; IY=2*PM+POSL*2*(Bl*22.5**2+74*5**3/12); IX=2*PS+POSL*2*PA*30**2+2*5*74**3/12
def pod(k,pas=True):
    """Podatności [rad/Nmm]; k: mnożnik pełzania wydruków"""
    s=lambda o:1/(1/(k*m_('siodlo_g',o)+m_('plyta_g',o)/2)+1/(k*m_('siodlo_d',o)+m_('plyta_g',o)/2))     # dwa siodła równolegle, pod każdym dwie płyty 5 mm
    return dict(j3=k*(m_('widelki')+m_('kolnierz')+m_('koncowka_2'))+52/(E*5968)+2/(LOZ*35**2),
      jp=k*m_('korpus')+(1/(KPAS*65**2) if pas else 1/(2*2000*51**2)),          # obrót na osi pochylenia, 35 za osią J3
      j2=k*(m_('koncowka_1')+m_('nasada_1'))+62/(E*31900)+2/(LOZ*35**2),
      j1=k*(m_('nasada_1')+m_('korpus_j1'))+85/(E*31900)+2/(LOZ*90**2)+m_('plyta_z')/2+1.2e-8,
      rb=320/(E*2*PM),rt=1/(24*E*PM*36**2/320**3+26000*2*5000/320),   # skręcanie pary profili: przeciwne zginanie obu + skręcanie własne
      sy=s('cy'),sx=s('cx'))
C,CL=pod(KD),pod(1.)
PL=242.; KOL=(130.,25.); BL=(135.,180.)          # środek płyty H2D od osi J3; kolumna i blat względem osi J1
W=dict(tool=(3.16,24.0,-4.0),l2=(2.04,150.5,0.9),l1=(2.41,151.4,0.6),z=(3.38,38.6,-18.6),x=(15.25,138.8,63.0))   # masa kg, środek wzdłuż i w bok od osi grupy (z modelu)
MR=sum(v[0] for v in W.values())
def ugiecie(lad,j1,j2,j3,z,rozbicie=False,wlasny=True):
    a1,a2,a3=map(math.radians,(j1,j1+j2,j1+j2+j3)); u=lambda a:np.array([math.cos(a),math.sin(a)]); v=lambda a:np.array([-math.sin(a),math.cos(a)])
    J1=np.zeros(2); J2=320*u(a1); J3=J2+320*u(a2); P=J3+PL*u(a3); PO=J3-35*u(a3); g=9.81; K=np.array(KOL); B=np.array(BL)
    gr=lambda n,o,a:(W[n][0]*g,o+W[n][1]*u(a)+W[n][2]*v(a))
    d={}
    for w,c in (([gr('tool',J3,a3),gr('l2',J2,a2),gr('l1',J1,a1),gr('z',J1,0),gr('x',J1,0)],C) if wlasny else ([],C),([(lad*g,P)],CL)):
        if not w: continue
        lok=dict(zip((3,2,1,0,9),range(5))) if len(w)==5 else {3:0,2:0,1:0,0:0,9:0}
        def S(r,ile): return sum(q*(p-r) for q,p in w[:ile])       # ile grup wisi za przekrojem
        def dod(n,x): d[n]=d.get(n,0)+float(x)
        T_=S(PO,1); dod('chwytak i J3',c['jp']*(T_@u(a3))*((P-PO)@u(a3))+c['j3']*S(J3,1)@(P-J3))
        dod('J2',c['j2']*S(J2,2)@(P-J2))
        for n,A_,B_,a,ile in (('profile L1',J1,J2,a1,2),('profile L2',J2,J3,a2,1)):
            m=(A_+B_)/2; s=S(m,ile); p=P-m; dod(n,c['rb']*(s@u(a))*(p@u(a))+c['rt']*(s@v(a))*(p@v(a)))
        dod('J1 i wózek Z',c['j1']*S(J1,3)@(P-J1))
        s=S(K,4); p=P-K; L=max(0,z-109,-89-z)+60; dod('kolumna',L/E*(s[0]*p[0]/IY+s[1]*p[1]/IX))
        dod('siodła i płyty X',c['sy']*s[0]*p[0]+c['sx']*s[1]*p[1])
        s=S(B,5); p=P-B; dod('blat',CB*s[1]*p[1]+KB*sum(q for q,_ in w))
    return d if rozbicie else sum(d.values())
def raport():
    ST=ik(-540,-184,90); PJ=ik(-540,-368,90); PR=ik(-595,-205,180)
    print(f'Profil 20x40: A={PA:.0f} mm2, I={PM/1e4:.2f} i {PS/1e4:.2f} cm4'); print(f'Kolumna: A={A:.0f} mm2, Ix={IX/1e4:.1f} cm4, Iy={IY/1e4:.1f} cm4')
    print('Podatności pod ciężarem własnym (pełzanie x2.5):',{k:f'{v:.2e}' for k,v in C.items()}); print('Podatności pod ładunkiem:',{k:f'{v:.2e}' for k,v in CL.items()})
    for n,a,z in (('stacja H2D',ST,158),('przejazd z płytą H2D',PJ,112),('przed krawędzią, +400',PR,400),('przed krawędzią, -400',PR,-400),('pełny wysięg w głąb, +226',(90,0,0),226)):
        d=ugiecie(LAD,*a,z,True); print(f"{n}: {sum(d.values()):.1f} mm, w tym ciężar własny {ugiecie(0,*a,z):.1f}, ładunek {LAD} kg {ugiecie(LAD,*a,z,wlasny=False):.1f}\n    "+', '.join(f'{k} {v:.2f}' for k,v in d.items()))
LAD=1.48
def zakladka(kat,built='/tmp/built.json'):
    """Te same wzory jako zakładka modelu z suwakami. Każda grupa obraca się wokół swojego przegubu, więc ramię zostaje na rysunku ciągłe"""
    from robot import Robot
    r=Robot(built,kat+'/main.asm.txt'); L={}; c=lambda v:f'{v:.4g} rad/N/mm'; mm=lambda v:f'{v:g} mm'
    for i,a in ((1,'j1'),(2,'j1 + j2'),(3,'j1 + j2 + j3')): L[f'c{i}']=f'cos({a})'; L[f's{i}']=f'sin({a})'
    ax=lambda w,b,i:(f'{w[1]:g} mm * c{i} - {w[2]:g} mm * s{i}'+b[0],f'{w[1]:g} mm * s{i} + {w[2]:g} mm * c{i}'+b[1])
    L.update(x2='main.l1 * c1',y2='main.l1 * s1',x3='x2 + main.l2 * c2',y3='y2 + main.l2 * s2',px=f'x3 + {PL:g} mm * c3',py=f'y3 + {PL:g} mm * s3',ox='x3 - 35 mm * c3',oy='y3 - 35 mm * s3')
    for n,(M,*_) in W.items(): L['f_'+n]=f'{M:g} kg * gravity'
    L['f_p']='ladunek * gravity'
    for n,p in (('tool',ax(W['tool'],(' + x3',' + y3'),3)),('l2',ax(W['l2'],(' + x2',' + y2'),2)),('l1',ax(W['l1'],('',''),1)),('z',(mm(W['z'][1]),mm(W['z'][2]))),('x',(mm(W['x'][1]),mm(W['x'][2]))),('p',('px','py'))): L['rx_'+n],L['ry_'+n]=p
    G5=('tool','l2','l1','z','x')
    def S(k,x0,y0,ile):
        for o,p0 in (('x',x0),('y',y0)): L[f'm{k}{o}']=' + '.join(f'f_{n} * (r{o}_{n} - ({p0}))' for n in G5[:ile]); L[f'n{k}{o}']=f'f_p * (r{o}_p - ({p0}))'
    S('p','ox','oy',1); S('3','x3','y3',1); S('b2','(x2 + x3) / 2','(y2 + y3) / 2',1); S('2','x2','y2',2); S('b1','x2 / 2','y2 / 2',2); S('1','0 mm','0 mm',3); S('k',mm(KOL[0]),mm(KOL[1]),4); S('t',mm(BL[0]),mm(BL[1]),5)
    # kąty: wektor nachylenia (gx, gy), ugięcie rośnie o g * przesunięcie
    L['lk']='(max(0 mm, os_z - 109 mm, -89 mm - os_z) + 60 mm) / 1 mm'
    for o,I_ in (('x',IY),('y',IX)): L['gk'+o]=f'{C["s"+("y" if o=="x" else "x")]:.4g} rad/N/mm * mk{o} + {CL["s"+("y" if o=="x" else "x")]:.4g} rad/N/mm * nk{o}'; L['gc'+o]=f'lk * {1/E/I_:.4g} rad/N/mm * (mk{o} + nk{o})'
    L['gt']=f'{CB} rad/N/mm * (mty + nty)'; L['gax']='gkx'; L['gay']='gt + gky'; L['gzx']='gax + gcx'; L['gzy']='gay + gcy'
    wz=lambda k,i:(f'(({k}x * c{i} + {k}y * s{i}) * {C["rb"]:.4g} rad/N/mm * c{i} - ({k}y * c{i} - {k}x * s{i}) * {C["rt"]:.4g} rad/N/mm * s{i})',f'(({k}x * c{i} + {k}y * s{i}) * {C["rb"]:.4g} rad/N/mm * s{i} + ({k}y * c{i} - {k}x * s{i}) * {C["rt"]:.4g} rad/N/mm * c{i})')
    for k,i in (('b1',1),('b2',2)):
        for o in 'xy': L[f's{k}{o}']=f'm{k}{o} + n{k}{o}'
        L[f'g{k}x'],L[f'g{k}y']=wz('s'+k,i)
    for a,b,j in (('g1','gz','1'),('g2','g1','2'),('g3','g2','3')):
        for o in 'xy': L[a+o]=f'{b}{o} + '+(f'gb{int(j)-1}{o} + ' if j!='1' else '')+f'{C["j"+j]:.4g} rad/N/mm * m{j}{o} + {CL["j"+j]:.4g} rad/N/mm * n{j}{o}'
    L['tp']=f'{C["jp"]:.4g} rad/N/mm * (mpx * c3 + mpy * s3) + {CL["jp"]:.4g} rad/N/mm * (npx * c3 + npy * s3)'
    L['gpx']='g3x + tp * c3'; L['gpy']='g3y + tp * s3'
    il=lambda g,x,y:f'({g}x * ({x}) + {g}y * ({y})) / 1 rad'
    L['w0']=f'{KB} mm/N * ('+' + '.join('f_'+n for n in (*G5,'p'))+')'; L['wk']=f'w0 + gt * {KOL[1]-BL[1]:g} mm / 1 rad'
    L['w1']='wk + '+il('gz',mm(-KOL[0]),mm(-KOL[1])); L['w2']='w1 + '+il('g1','x2','y2')+' + '+il('gb1','x2 / 2','y2 / 2')
    L['w3']='w2 + '+il('g2','x3 - x2','y3 - y2')+' + '+il('gb2','(x3 - x2) / 2','(y3 - y2) / 2'); L['wo']='w3 + '+il('g3','ox - x3','oy - y3'); L['w4']='wo + '+il('gp','px - ox','py - oy')
    for a,g_,b in (('1','g1','gb1'),('2','g2','gb2')):
        for o in 'xy': L[f'h{a}{o}']=f'{g_}{o} + {b}{o} / 2'; L[f'e{a}{o}']=f'{g_}{o} + {b}{o}'
    L['nach']='sqrt(gpx^2 + gpy^2)'
    for i in '12': L['sr'+i]=f'sqrt((m{i}x + n{i}x)^2 + (m{i}y + n{i}y)^2) / {2*PM/20:.0f} mm^3'
    L['swal']='sqrt((m1x + n1x)^2 + (m1y + n1y)^2) / 2127 mm^3'; L['skol']=f'abs(mkx + nkx) * 25 mm / {IY:.0f} mm^4 + abs(mky + nky) * 40 mm / {IX:.0f} mm^4'
    # grupy brył: nazwa: (części, kąt, ugięcie w przegubie, x, y, z przegubu)
    q0=r.q0; T=r.T(q0); gr={}; a1=math.radians(q0['j1']); a2=a1+math.radians(q0['j2']); O={j:np.array(r.J[j]['axis'][0][:2]) for j in('j1','j2')}
    LUZ=('prow_x','k_')
    for n in r.body:
        g=r.grupa[n]
        if g in('stale','d_x1','d_h2d'): continue
        if g in('j1','j2'):
            P,_=r.shape[r.body[n]]; X=(P.min(0)+P.max(0))/2; X=(r.M0[n]@np.r_[X,1])[:2]-O[g]; a=a1 if g=='j1' else a2; d=X@[math.cos(a),math.sin(a)]; k=g+('n' if d<95 else 'k' if d>262 else 's')
        else: k={'pochylenie':'chw','posuw':'chw','szczeki':'chw','plyta':'chw'}.get(g,g)
        gr.setdefault(k,[]).append(n)
    zz=lambda d:f'main.h_blatu - 16 mm + os_z + {d} mm'; X_=lambda v:f'os_x + {v}'; Y_=lambda v:f'{v} - 150 mm'
    D=dict(os_x=('ga','wk',mm(KOL[0]),mm(KOL[1]),'main.h_blatu + 28 mm'),os_z=('gz','w1','0 mm','0 mm',zz(-15)),j1n=('g1','w1','0 mm','0 mm',zz(67)),j1s=('h1','w1','0 mm','0 mm',zz(67)),j1k=('e1','w2','x2','y2',zz(67)),
      j2n=('g2','w2','x2','y2',zz(131)),j2s=('h2','w2','x2','y2',zz(131)),j2k=('e2','w3','x3','y3',zz(131)),j3=('g3','w3','x3','y3',zz(80)),chw=('gp','wo','ox','oy',zz(17)))
    mv=[]; maps=[]
    for k,b in gr.items():
        g,w,x,y,z=D[k]; P=[X_(x),Y_(y),z]
        mv+=[dict(parts=b,turn=f'-({g}y) * skala',axis='x',about=P),dict(parts=b,turn=f'{g}x * skala',axis='y',about=P),dict(parts=b,by=[0,0,f'-({w}) * skala'])]
        maps.append(dict(name='Ugięcie',shownAs='length (mm)',range=[0,'25 mm'],parts=b,value=f'{w} + ({g}x * (x - ({P[0]})) + {g}y * (y - ({P[1]}))) / 1 rad'))
    for p,v in ((['profil_1l','profil_1p'],'sr1'),(['profil_2l','profil_2p'],'sr2'),(['wal_j1'],'swal'),(['profil_kp','profil_kt','blacha_kp','blacha_kt'],'skol')): maps.append(dict(name='Naprężenie',shownAs='stress (MPa)',range=[0,'40 MPa'],parts=p,value=v))
    tab=dict(title='Ugięcie robota',about='Ugięcie i naprężenia przy zmianie ładunku i wysięgu',show='model',format='4.158',headline='Płyta opada o {w4 as length (mm):1}',
      note='Obliczenie z podatności części, bez luzów. Ciężar własny z pełzaniem, ładunek sprężyście.',let=L,look=[-0.6,-1,0.7],hide=[n for n in r.body if r.grupa[n] in('stale','d_x1','d_h2d')],
      rows=[dict(name='Ładunek',slider='ladunek',range=[0,'3 kg'],start='1.48 kg',shownAs='mass',value='{ladunek as mass (kg):2}'),dict(name='Obrót J1',slider='j1',range=['80 deg','280 deg'],shownAs='angle'),dict(name='Obrót J2',slider='j2',range=['-150 deg','150 deg'],shownAs='angle'),
        dict(name='Oś Z',slider='os_z',range=['-400 mm','412 mm'],shownAs='length (mm)'),dict(name='Powiększenie',slider='skala',range=[0,20],start=5,step=1,value='{skala:0}x'),
        dict(name='Pochylenie płyty',value='{nach as angle:2}'),dict(name='Przegub J3',value='{w3 as length (mm):1}'),dict(name='Profile L1',value='{sr1 as stress (MPa):1}',bar='sr1 / 200 MPa',warn='(sr1 - 100 MPa) / 1 MPa'),dict(name='Wał J1',value='{swal as stress (MPa):1}',bar='swal / 276 MPa',warn='(swal - 138 MPa) / 1 MPa'),dict(name='Kolumna',value='{skol as stress (MPa):1}',bar='skol / 200 MPa',warn='(skol - 100 MPa) / 1 MPa')],
      charts=[dict(name='Ugięcie płyty',shownAs='length (mm)',x='ladunek',label='Ładunek',lines=[dict(name='Płyta',y='w4'),dict(name='Przegub J3',y='w3',dashed=True)])],maps=maps,moves=mv)
    json.dump(tab,open(kat+'/ugiecie.tab.txt','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': raport()
if __name__=='__main__' and len(sys.argv)>1: zakladka(sys.argv[1],*sys.argv[2:])
