#!/usr/bin/env python3
"""Ugięcie końca tacy: metoda obciążeń jednostkowych na podatnościach kątowych przegubów, rur, kolumny i blatu.
Te same wzory są w zakładce "Ugięcie" modelu. Użycie: ugiecia.py [KATALOG_PROJEKTU] (z katalogiem zapisuje zakładkę)"""
import math,json,sys
import numpy as np
from zloz import ik
KRZYWKA=0.24                # mm, ugięcie krawędzi krzywki pod rolką z testu t22
KD=2.5                      # ile razy wydruk pod stałym obciążeniem jest miększy niż w obliczeniu sprężystym (pełzanie; test w modelu / mes.py = 1.4-2.7)
MES=json.load(open(__file__.rsplit('/',1)[0]+'/podatnosci.json')) if '/' in __file__ else json.load(open('podatnosci.json'))   # rad/Nmm z mes.py, 6 obrysów i 20 %
m_=lambda n,o='cy': MES[n][o]
E=69000.; LOZ=2e4           # N/mm sztywność promieniowa łożyska 6806/6804 (przyjęta)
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
KRZ=(KRZYWKA+0.072+0.098)/79   # mm/N: ugięcie krzywki, nośnika szczęk i wspornika rolki z testów t22, t25, t26, siła 79 N; ramię rolki 90 mm
C={  # rad/Nmm
 'j3':KD*(m_('korpus')+m_('widelki')+m_('kolnierz')+m_('koncowka_2'))+120/(E*6836)+2/(LOZ*33**2)+KRZ/90**2,
 'j2':KD*(m_('koncowka_1')+m_('nasada_1'))+80/(E*31900)+2/(LOZ*33**2),
 'j1':KD*(m_('nasada_1')+m_('korpus_j1'))+100/(E*31900)+2/(LOZ*66**2)+m_('plyta_z')+2e-9,
 'rb':320/(E*2*PM),'rt':1/(24*E*PM*36**2/320**3+26000*2*5000/320),   # skręcanie pary profili: przeciwne zginanie obu + skręcanie własne
 'sy':KD*m_('siodlo_g')+m_('plyta_g')+5e-10,'sx':KD*m_('siodlo_g','cx')+m_('plyta_g','cx')+2.2e-8}
KB=2.7e-3                   # mm/N ugięcie krawędzi blatu z testu
W=dict(tool=(2.40,45),l2=(1.76,139),l1=(2.09,148),z=(2.64,0),x=(14.33,0)); LAD=1.48; PL=242.; MR=23.2; BY=180.; XM=(-138.,63.); ZM=(-39.,-16.)   # masa kg, odległość środka od osi grupy
def ugiecie(lad,j1,j2,j3,z,rozbicie=False):
    a1,a2,a3=map(math.radians,(j1,j1+j2,j1+j2+j3)); u=lambda a:np.array([math.cos(a),math.sin(a)])
    J1=np.zeros(2); J2=320*u(a1); J3=J2+320*u(a2); P=J3+PL*u(a3)       # P: środek płyty H2D
    g=9.81; (mt,rt_),(m2_,r2_),(m1_,r1_)=W['tool'],W['l2'],W['l1']; mz=W['z'][0]; mx_=W['x'][0]
    w=[(mt*g,J3+rt_*u(a3)),(m2_*g,J2+r2_*u(a2)),(m1_*g,r1_*u(a1)),(lad*g,P)]
    def S(r,ks): return sum(w[k][0]*(w[k][1]-r) for k in ks)
    d={}
    d['narzędzie i J3']=C['j3']*S(J3,(0,3))@(P-J3)
    d['J2']=C['j2']*S(J2,(0,1,3))@(P-J2)
    m1=J2/2; e=u(a1); n=np.array([-e[1],e[0]]); s=S(m1,(0,1,3)); p=P-m1
    d['profile L1']=C['rb']*(s@e)*(p@e)+C['rt']*(s@n)*(p@n)
    m2=(J2+J3)/2; e=u(a2); n=np.array([-e[1],e[0]]); s=S(m2,(0,3)); p=P-m2
    d['profile L2']=C['rb']*(s@e)*(p@e)+C['rt']*(s@n)*(p@n)
    d['J1 i wózek Z']=C['j1']*S(J1,(0,1,2,3))@(P-J1)
    K=np.array([-135.,25.]); s=S(K,(0,1,2,3))+mz*g*(np.array(ZM)-K); p=P-K
    L=abs(z-109); d['kolumna']=L/E*(s[0]*p[0]/IY+s[1]*p[1]/IX)
    B=np.array([-135.,BY]); s=S(B,(0,1,2,3))+mz*g*(np.array(ZM)-B)+mx_*g*(np.array(XM)-B); p=P-B
    d['siodło i płyta X']=C['sy']*s[0]*p[0]+(C['sx']-2.2e-8)*s[1]*p[1]
    d['blat']=2.2e-8*s[1]*p[1]+KB*(MR+lad)*g
    return d if rozbicie else sum(d.values())
def raport():
    ST=ik(150,144,90); PR=ik(600,-195,0)
    print(f'Profil 20x40: A={PA:.0f} mm2, I={PM/1e4:.2f} i {PS/1e4:.2f} cm4'); print(f'Kolumna: A={A:.0f} mm2, Ix={IX/1e4:.1f} cm4, Iy={IY/1e4:.1f} cm4'); print('Podatności:',{k:f'{v:.2e}' for k,v in C.items()})
    for n,a,z in (('stacja H2D',ST,260),('przed krawędzią, +400',PR,400),('przed krawędzią, -400',PR,-400),('pełny wysięg w głąb, +226',(90,0,0),226)):
        d=ugiecie(LAD,*a,z,True); print(f"{n}: {sum(d.values()):.2f} mm, bez ładunku {ugiecie(0,*a,z):.2f}, przyrost od ładunku {LAD} kg {ugiecie(LAD,*a,z)-ugiecie(0,*a,z):.2f}\n    "+', '.join(f'{k} {v:.2f}' for k,v in d.items()))
if __name__=='__main__': raport()
def ukryte(kat):
    """Wszystko poza robotem"""
    from robot import Robot; import subprocess,os; b='/tmp/built.json'; r=Robot(b,kat+'/main.asm.txt'); return [n for n in r.body if r.grupa[n] in('stale','d_x1','d_h2d') and n!='blat']
def zakladka(kat):
    """Zapisuje te same wzory jako zakładkę modelu z suwakami"""
    L={}; g='newtons_per_gram'
    for i,a in ((1,'j1'),(2,'j1 + j2'),(3,'j1 + j2 + j3')): L[f'c{i}']=f'cos({a})'; L[f's{i}']=f'sin({a})'
    L['x2']='main.l1 * c1'; L['y2']='main.l1 * s1'; L['x3']='x2 + main.l2 * c2'; L['y3']='y2 + main.l2 * s2'; L['px']=f'x3 + {PL:g} * c3'; L['py']=f'y3 + {PL:g} * s3'
    L['f0']=f'2400 * {g}'; L['f1']=f'1760 * {g}'; L['f2']=f'2090 * {g}'; L['f3']=f'ladunek * {g}'; L['f4']=f'2640 * {g}'; L['f5']=f'14330 * {g}'
    r=[('x3 + 45 * c3','y3 + 45 * s3'),('x2 + 139 * c2','y2 + 139 * s2'),('148 * c1','148 * s1'),('px','py'),('-39','-16'),('-138','63')]
    for k,(a,b) in enumerate(r): L[f'rx{k}']=a; L[f'ry{k}']=b
    S=lambda ax,x0,ks:' + '.join(f'f{k} * (r{ax}{k} - ({x0}))' for k in ks)
    def mom(n,x0,y0,ks): L[f'mx{n}']=S('x',x0,ks); L[f'my{n}']=S('y',y0,ks)
    mom(3,'x3','y3',(0,3)); mom(2,'x2','y2',(0,1,3)); mom(1,'0','0',(0,1,2,3)); mom(12,'x2 / 2','y2 / 2',(0,1,3)); mom(23,'(x2 + x3) / 2','(y2 + y3) / 2',(0,3)); mom(0,'-135','25',(0,1,2,3,4)); mom(9,'-135','180',(0,1,2,3,4,5))
    # kąty pochylenia (wektor: gradient ugięcia) kolejnych grup
    def rura(i,m): 
        return (f'{C["rb"]:.4g} * (mx{m} * c{i} + my{m} * s{i})',f'{C["rt"]:.4g} * (my{m} * c{i} - mx{m} * s{i})')
    L['kol']='abs(os_z - 109) / 69000'
    L['tz_x']=f'kol / {IY:.0f} * mx0 + {C["sy"]:.4g} * mx9'; L['tz_y']=f'kol / {IX:.0f} * my0 + {C["sx"]:.4g} * my9'
    L['t1_x']=f'tz_x + {C["j1"]:.4g} * mx1'; L['t1_y']=f'tz_y + {C["j1"]:.4g} * my1'
    for i,m in ((1,12),(2,23)):
        L[f'b{i}'],L[f't{i}']=rura(i,m); L[f'g{i}_x']=f'b{i} * c{i} - t{i} * s{i}'; L[f'g{i}_y']=f'b{i} * s{i} + t{i} * c{i}'
    L['w0']=f'{KB} * (f3 + 23200 * {g})'
    L['w1']='w0 + tz_x * 135 - tz_y * 25 - 155 * '+f'{C["sx"]:.4g} * my9'      # J1: kolumna obraca się wokół (-135, 25), siodło wokół (-135, 180)
    L['w2']='w1 + t1_x * x2 + t1_y * y2 + (g1_x * x2 + g1_y * y2) / 2'
    L['t2_x']=f't1_x + g1_x + {C["j2"]:.4g} * mx2'; L['t2_y']=f't1_y + g1_y + {C["j2"]:.4g} * my2'
    L['w3']='w2 + t2_x * (x3 - x2) + t2_y * (y3 - y2) + (g2_x * (x3 - x2) + g2_y * (y3 - y2)) / 2'
    L['t3_x']=f't2_x + g2_x + {C["j3"]:.4g} * mx3'; L['t3_y']=f't2_y + g2_y + {C["j3"]:.4g} * my3'
    L['w4']=f'w3 + t3_x * {PL:g} * c3 + t3_y * {PL:g} * s3'
    L['wk']='w3 + t3_x * 320 * c3 + t3_y * 320 * s3'
    L['sr1']=f'sqrt(mx1^2 + my1^2) / (2 * {PM/20:.0f})'; L['sr2']=f'sqrt(mx2^2 + my2^2) / (2 * {PM/20:.0f})'; L['swal']='sqrt(mx1^2 + my1^2) / 2127'; L['swal2']='sqrt(mx2^2 + my2^2) / 2127'; L['swal3']='sqrt(mx3^2 + my3^2) / 684'
    L['skol']=f'(abs(mx0) * 25 / {IY:.0f} + abs(my0) * 40 / {IX:.0f})'
    gr=[(['plyta_z','korpus_j1','przekl_j1','silnik_j1','nasada_1','kolo_j1','pas_j1','loz_j1g','loz_j1d'],'w1'),(['profil_1l','profil_1p','plyta_m2','przekl_j2','silnik_j2'],'(w1 + w2) / 2'),(['koncowka_1','nasada_2','kolo_j2','pas_j2','loz_j2g','loz_j2d'],'w2'),(['profil_2l','profil_2p','plyta_m3','silnik_j3'],'(w2 + w3) / 2'),(['koncowka_2','kolnierz','widelki','policzek_l','policzek_p','os_poch','korpus','kolo_j3','pas_j3'],'w3'),(['szczeka_d','nosnik','wsp_rolki','rolka_k','serwo','wozek_u','szczeka_g','oprawka_1','oprawka_2'],'(w3 + w4) / 2'),(['belka','taca_l','taca_p','szyna_u','arkusz_r','zaczep_r','wydruk_r'],'w4'),(['napinacz'],'wk'),(['profil_kp','profil_kt','blacha_kp','blacha_kt','szyna_z','siodlo_g','siodlo_d','plyta_g'],'w0')]
    maps=[dict(name='Ugięcie',shownAs='length (mm)',range=[0,25],parts=p,value=v) for p,v in gr]
    st=[(['profil_1l','profil_1p'],'sr1'),(['profil_2l','profil_2p'],'sr2'),(['wal_j1'],'swal'),(['wal_j2'],'swal2'),(['wal_j3'],'swal3'),(['profil_kp','profil_kt','blacha_kp','blacha_kt'],'skol')]
    maps+=[dict(name='Naprężenie',shownAs='stress (MPa)',range=[0,40],parts=p,value=v) for p,v in st]
    mv=[dict(parts=p,by=['0','0',f'-{v} * skala' if '(' in v or len(v)<4 else v]) for p,v in gr[:-1]]
    mv+=[dict(parts=['wal_j1','pierscien_j1','kolo_j1m','oprawa_nakretki','nakretka','wozek_zd','wozek_zg'],by=['0','0','-w1 * skala']),dict(parts=['wal_j2','pierscien_j2','kolo_j2m'],by=['0','0','-w2 * skala']),dict(parts=['kolo_j3m'],by=['0','0','-(w2 + w3) / 2 * skala']),dict(parts=['wal_j3','loz_j3g','loz_j3d','silnik_u','kolo_um','pas_u'],by=['0','0','-w3 * skala']),dict(parts=['os_szczek','ciegno','guma_d1','guma_d2','guma_g1','guma_g2','sprezyna_1','sprezyna_2','pinda'],by=['0','0','-(w3 + w4) / 2 * skala']),dict(parts=['rolka_u'],by=['0','0','-wk * skala'])]
    stat=['blat']
    tab=dict(title='Ugięcie robota',about='Ugięcie i naprężenia przy zmianie ładunku i wysięgu',show='model',format='3.154',
      headline='Taca opada o {w4 as length (mm):1}',note='Obliczenie z podatności części, bez luzów. Kolor pokazuje ugięcie albo naprężenie.',
      let=L,look=[-0.6,-1,0.7],hide=ukryte(kat),
      rows=[dict(name='Ładunek',slider='ladunek',range=[0,3000],start=1480,shownAs='mass',value='{ladunek as mass (kg):2}'),
        dict(name='Obrót J1',slider='j1',range=[-95,100],value='{j1:0}°',color=None),dict(name='Obrót J2',slider='j2',range=[-150,150],value='{j2:0}°'),
        dict(name='Oś Z',slider='os_z',range=[-400,412],value='{os_z:0} mm'),dict(name='Powiększenie',slider='skala',range=[0,30],start=10,step=1,value='{skala:0}x'),
        dict(name='Profile L1',value='{sr1 as stress (MPa):1}',bar='sr1 / 200',warn='sr1 - 100'),dict(name='Wał J1',value='{swal as stress (MPa):1}',bar='swal / 276',warn='swal - 138'),dict(name='Kolumna',value='{skol as stress (MPa):1}',bar='skol / 200',warn='skol - 100')],
      charts=[dict(name='Ugięcie tacy',shownAs='length (mm)',x='ladunek',label='Ładunek',lines=[dict(name='Taca',y='w4'),dict(name='Przegub J3',y='w3',dashed=True)])],maps=maps,moves=mv)
    for r_ in tab['rows']: r_.pop('color',None)
    json.dump(tab,open(kat+'/ugiecie.tab.txt','w'),ensure_ascii=False,indent=1)
if __name__=='__main__' and len(sys.argv)>1: zakladka(sys.argv[1])
