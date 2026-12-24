#!/usr/bin/env python3
"""Ugięcie końca tacy: metoda obciążeń jednostkowych na podatnościach kątowych przegubów, rur, kolumny i blatu.
Te same wzory są w zakładce "Ugięcie" modelu. Użycie: ugiecia.py [KATALOG_PROJEKTU] (z katalogiem zapisuje zakładkę)"""
import math,json,sys
import numpy as np
from zloz import ik
KD=2.5                      # ile razy wydruk jest miększy niż w obliczeniu sprężystym (wypełnienie, pełzanie, test w modelu)
E=69000.; LOZ=2e4           # N/mm sztywność promieniowa łożyska 6806/6804 (przyjęta)
# przekrój kolumny 40x80 z modelu
from shapely.geometry import box,Point
from shapely import affinity as af
def kol():
    r=box(15.5,-4.1,20.5,4.1).union(box(8.25,-8,15.75,8)); s=box(-20,-40,20,40)
    for y in(-20,20):
        for a in(0,180): s=s.difference(af.translate(af.rotate(r,a,origin=(0,0)),0,y))
    s=s.difference(af.translate(af.rotate(r,90,origin=(0,0)),0,20)).difference(af.translate(af.rotate(r,270,origin=(0,0)),0,-20))
    for x in(-13.5,13.5):
        for y in(-33.5,33.5): s=s.difference(box(x-4.5,y-4.5,x+4.5,y+4.5))
    s=s.difference(box(-16.5,-8.5,16.5,8.5))
    for y in(-20,20): s=s.difference(Point(0,y).buffer(3.4))
    # momenty bezwładności przez siatkę
    n=0.25; X,Y=np.meshgrid(np.arange(-20+n/2,20,n),np.arange(-40+n/2,40,n)); from shapely import contains_xy
    k=contains_xy(s,X,Y); return s.area,(k*Y*Y).sum()*n*n,(k*X*X).sum()*n*n
A,IX,IY=kol()
C={  # rad/Nmm
 'j3':KD*(1.68e-7+4.14e-7+1.34e-8)+120/(E*6836)+2/(LOZ*33**2),
 'j2':KD*(0.86e-8+1.86e-8)+80/(E*31900)+2/(LOZ*33**2),
 'j1':KD*(1.86e-8+2.12e-8)+100/(E*31900)+2/(LOZ*66**2)+3.8e-9+2e-9,
 'rb':320/(E*2*44459),'rt':320/(26000*2*4*(38*18)**2*2/112),
 'sy':KD*1.51e-8+4.6e-9+5e-10,'sx':KD*0.62e-8+1.2e-8+2.2e-8}
KB=2.7e-3                   # mm/N ugięcie krawędzi blatu z testu
W=dict(tool=(1.67,45),l2=(1.57,130),l1=(1.96,190),z=(2.47,0))   # masa kg, odległość środka od osi grupy
def ugiecie(lad,j1,j2,j3,z,rozbicie=False):
    a1,a2,a3=map(math.radians,(j1,j1+j2,j1+j2+j3)); u=lambda a:np.array([math.cos(a),math.sin(a)])
    J1=np.zeros(2); J2=320*u(a1); J3=J2+320*u(a2); P=J3+190*u(a3)       # P: środek arkusza
    g=9.81; w=[(1.67*g,J3+45*u(a3)),(1.57*g,J2+130*u(a2)),(1.96*g,190*u(a1)),(lad*g,P)]
    def S(r,ks): return sum(w[k][0]*(w[k][1]-r) for k in ks)
    d={}
    d['narzędzie i J3']=C['j3']*S(J3,(0,3))@(P-J3)
    d['J2']=C['j2']*S(J2,(0,1,3))@(P-J2)
    m1=J2/2; e=u(a1); n=np.array([-e[1],e[0]]); s=S(m1,(0,1,3)); p=P-m1
    d['rury L1']=C['rb']*(s@e)*(p@e)+C['rt']*(s@n)*(p@n)
    m2=(J2+J3)/2; e=u(a2); n=np.array([-e[1],e[0]]); s=S(m2,(0,3)); p=P-m2
    d['rury L2']=C['rb']*(s@e)*(p@e)+C['rt']*(s@n)*(p@n)
    d['J1 i wózek Z']=C['j1']*S(J1,(0,1,2,3))@(P-J1)
    K=np.array([-135.,25.]); s=S(K,(0,1,2,3))+2.47*g*(np.array([-40.,-20])-K); p=P-K
    L=abs(z-109); d['kolumna']=L/E*(s[0]*p[0]/IY+s[1]*p[1]/IX)
    B=np.array([-135.,140.]); s=S(B,(0,1,2,3))+2.47*g*(np.array([-40.,-20])-B)+13.7*g*(np.array([-135.,-20])-B); p=P-B
    d['siodło i płyta X']=C['sy']*s[0]*p[0]+(C['sx']-2.2e-8)*s[1]*p[1]
    d['blat']=2.2e-8*s[1]*p[1]+KB*(21.4+lad)*g
    return d if rozbicie else sum(d.values())
def raport():
    ST=ik(150,23.5,90); PR=ik(600,-165,0)
    print(f'Kolumna: A={A:.0f} mm2, Ix={IX/1e4:.1f} cm4, Iy={IY/1e4:.1f} cm4'); print('Podatności:',{k:f'{v:.2e}' for k,v in C.items()})
    for n,a,z in (('stacja',ST,104),('przed krawędzią, +400',PR,400),('przed krawędzią, -400',PR,-400),('pełny wysięg w głąb, +226',(90,0,0),226)):
        d=ugiecie(1.39,*a,z,True); print(f"{n}: {sum(d.values()):.2f} mm, bez ładunku {ugiecie(0,*a,z):.2f}, przyrost od ładunku 1.39 kg {ugiecie(1.39,*a,z)-ugiecie(0,*a,z):.2f}\n    "+', '.join(f'{k} {v:.2f}' for k,v in d.items()))
if __name__=='__main__': raport()
def ukryte(kat):
    """Wszystko poza robotem"""
    import re; t=open(kat+'/main.asm.txt').read(); return re.findall(r'joint j_(?!plyta)(\w+) = fixed\((?:m_|arkusz_[mp]?[r]?\d)',t)
def zakladka(kat):
    """Zapisuje te same wzory jako zakładkę modelu z suwakami"""
    L={}; g='newtons_per_gram'
    for i,a in ((1,'j1'),(2,'j1 + j2'),(3,'j1 + j2 + j3')): L[f'c{i}']=f'cos({a})'; L[f's{i}']=f'sin({a})'
    L['x2']='main.l1 * c1'; L['y2']='main.l1 * s1'; L['x3']='x2 + main.l2 * c2'; L['y3']='y2 + main.l2 * s2'; L['px']='x3 + 190 * c3'; L['py']='y3 + 190 * s3'
    L['f0']=f'1670 * {g}'; L['f1']=f'1570 * {g}'; L['f2']=f'1960 * {g}'; L['f3']=f'ladunek * {g}'; L['f4']=f'2470 * {g}'; L['f5']=f'13700 * {g}'
    r=[('x3 + 45 * c3','y3 + 45 * s3'),('x2 + 130 * c2','y2 + 130 * s2'),('190 * c1','190 * s1'),('px','py'),('-40','-20'),('-135','-20')]
    for k,(a,b) in enumerate(r): L[f'rx{k}']=a; L[f'ry{k}']=b
    S=lambda ax,x0,ks:' + '.join(f'f{k} * (r{ax}{k} - ({x0}))' for k in ks)
    def mom(n,x0,y0,ks): L[f'mx{n}']=S('x',x0,ks); L[f'my{n}']=S('y',y0,ks)
    mom(3,'x3','y3',(0,3)); mom(2,'x2','y2',(0,1,3)); mom(1,'0','0',(0,1,2,3)); mom(12,'x2 / 2','y2 / 2',(0,1,3)); mom(23,'(x2 + x3) / 2','(y2 + y3) / 2',(0,3)); mom(0,'-135','25',(0,1,2,3,4)); mom(9,'-135','140',(0,1,2,3,4,5))
    # kąty pochylenia (wektor: gradient ugięcia) kolejnych grup
    def rura(i,m): 
        return (f'{C["rb"]:.4g} * (mx{m} * c{i} + my{m} * s{i})',f'{C["rt"]:.4g} * (my{m} * c{i} - mx{m} * s{i})')
    L['kol']='abs(os_z - 109) / 69000'
    L['tz_x']=f'kol / {IY:.0f} * mx0 + {C["sy"]:.4g} * mx9'; L['tz_y']=f'kol / {IX:.0f} * my0 + {C["sx"]:.4g} * my9'
    L['t1_x']=f'tz_x + {C["j1"]:.4g} * mx1'; L['t1_y']=f'tz_y + {C["j1"]:.4g} * my1'
    for i,m in ((1,12),(2,23)):
        L[f'b{i}'],L[f't{i}']=rura(i,m); L[f'g{i}_x']=f'b{i} * c{i} - t{i} * s{i}'; L[f'g{i}_y']=f'b{i} * s{i} + t{i} * c{i}'
    L['w0']=f'{KB} * (f3 + 21400 * {g})'
    L['w1']='w0 + tz_x * 135 - tz_y * 25 - 115 * '+f'{C["sx"]:.4g} * my9'      # J1: kolumna obraca się wokół (-135, 25), siodło wokół (-135, 140)
    L['w2']='w1 + t1_x * x2 + t1_y * y2 + (g1_x * x2 + g1_y * y2) / 2'
    L['t2_x']=f't1_x + g1_x + {C["j2"]:.4g} * mx2'; L['t2_y']=f't1_y + g1_y + {C["j2"]:.4g} * my2'
    L['w3']='w2 + t2_x * (x3 - x2) + t2_y * (y3 - y2) + (g2_x * (x3 - x2) + g2_y * (y3 - y2)) / 2'
    L['t3_x']=f't2_x + g2_x + {C["j3"]:.4g} * mx3'; L['t3_y']=f't2_y + g2_y + {C["j3"]:.4g} * my3'
    L['w4']='w3 + t3_x * 190 * c3 + t3_y * 190 * s3'
    L['wk']='w3 + t3_x * 320 * c3 + t3_y * 320 * s3'
    L['sr1']='sqrt(mx1^2 + my1^2) / (2 * 2223)'; L['sr2']='sqrt(mx2^2 + my2^2) / (2 * 2223)'; L['swal']='sqrt(mx1^2 + my1^2) / 2127'; L['swal2']='sqrt(mx2^2 + my2^2) / 2127'; L['swal3']='sqrt(mx3^2 + my3^2) / 684'
    L['skol']=f'(abs(mx0) * 20 / {IY:.0f} + abs(my0) * 40 / {IX:.0f})'
    gr=[(['plyta_z','korpus_j1','przekl_j1','silnik_j1','nasada_1','kolo_j1','pas_j1','loz_j1g','loz_j1d'],'w1'),(['rura_1l','rura_1p','plyta_m2','przekl_j2','silnik_j2'],'(w1 + w2) / 2'),(['koncowka_1','nasada_2','kolo_j2','pas_j2','loz_j2g','loz_j2d'],'w2'),(['rura_2l','rura_2p','plyta_m3','silnik_j3'],'(w2 + w3) / 2'),(['koncowka_2','kolnierz','korpus','kolo_j3','pas_j3'],'w3'),(['zabierak','wozek_u'],'(w3 + w4) / 2'),(['belka','taca_l','taca_p','szyna_u','arkusz_r','stopka_r','nakladka_r','wydruk_r'],'w4'),(['napinacz'],'wk'),(['kolumna','szyna_z','siodlo_g','siodlo_d','plyta_g'],'w0')]
    maps=[dict(name='Ugięcie',shownAs='length (mm)',range=[0,15],parts=p,value=v) for p,v in gr]
    st=[(['rura_1l','rura_1p'],'sr1'),(['rura_2l','rura_2p'],'sr2'),(['wal_j1'],'swal'),(['wal_j2'],'swal2'),(['wal_j3'],'swal3'),(['kolumna'],'skol')]
    maps+=[dict(name='Naprężenie',shownAs='stress (MPa)',range=[0,40],parts=p,value=v) for p,v in st]
    mv=[dict(parts=p,by=['0','0',f'-{v} * skala' if '(' in v or len(v)<4 else v]) for p,v in gr[:-1]]
    mv+=[dict(parts=['wal_j1','pierscien_j1','kolo_j1m','oprawa_nakretki','nakretka','wozek_zd','wozek_zg'],by=['0','0','-w1 * skala']),dict(parts=['wal_j2','pierscien_j2','kolo_j2m'],by=['0','0','-w2 * skala']),dict(parts=['kolo_j3m'],by=['0','0','-(w2 + w3) / 2 * skala']),dict(parts=['wal_j3','loz_j3g','loz_j3d','silnik_u','kolo_um','pas_u'],by=['0','0','-w3 * skala']),dict(parts=['kolek_1','kolek_2','pinda'],by=['0','0','-(w3 + w4) / 2 * skala']),dict(parts=['rolka_u'],by=['0','0','-wk * skala'])]
    stat=['blat','kolumna']
    tab=dict(title='Ugięcie robota',about='Ugięcie i naprężenia przy zmianie ładunku i wysięgu',show='model',format='3.154',
      headline='Taca opada o {w4 as length (mm):1}',note='Obliczenie z podatności części, bez luzów. Kolor pokazuje ugięcie albo naprężenie.',
      let=L,look=[-0.6,-1,0.7],hide=ukryte(kat),
      rows=[dict(name='Ładunek',slider='ladunek',range=[0,3000],start=1390,shownAs='mass',value='{ladunek as mass (kg):2}'),
        dict(name='Obrót J1',slider='j1',range=[-95,100],value='{j1:0}°',color=None),dict(name='Obrót J2',slider='j2',range=[-150,150],value='{j2:0}°'),
        dict(name='Oś Z',slider='os_z',range=[-400,400],value='{os_z:0} mm'),dict(name='Powiększenie',slider='skala',range=[0,30],start=10,step=1,value='{skala:0}x'),
        dict(name='Rury L1',value='{sr1 as stress (MPa):1}',bar='sr1 / 150',warn='sr1 - 75'),dict(name='Wał J1',value='{swal as stress (MPa):1}',bar='swal / 276',warn='swal - 138'),dict(name='Kolumna',value='{skol as stress (MPa):1}',bar='skol / 145',warn='skol - 72')],
      charts=[dict(name='Ugięcie tacy',shownAs='length (mm)',x='ladunek',label='Ładunek',lines=[dict(name='Taca',y='w4'),dict(name='Przegub J3',y='w3',dashed=True)])],maps=maps,moves=mv)
    for r_ in tab['rows']: r_.pop('color',None)
    json.dump(tab,open(kat+'/ugiecie.tab.txt','w'),ensure_ascii=False,indent=1)
if __name__=='__main__' and len(sys.argv)>1: zakladka(sys.argv[1])
