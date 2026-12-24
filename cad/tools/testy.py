#!/usr/bin/env python3
"""Zapisuje definicje testów wytrzymałościowych. Obciążenia z masy.py (pełny wysięg i pozycja przed krawędzią),
ładunek 1.39 kg, współczynnik dynamiczny 1.25. Użycie: testy.py KATALOG_PROJEKTU"""
import json,sys
D=1.25; g=9.81
F1=7.07*g*D; L1x=34.5e3*D/F1          # J1: siła i ramię
F2=4.96*g*D; L2x=15.9e3*D/F2          # J2
FX=23.7*g*D                           # cały robot na płycie X
FZ=9.62*g*D; MZ=41.9e3*D              # wózek Z
Fj1=round(34.5e3*D/66); Fj2=round(15.9e3*D/33)   # pary sił na łożyskach
def grid(cx,cy,dx,dy): return [(cx+i*dx/2,cy+j*dy/2) for i in(-1,1) for j in(-1,1)]
T={}
def t(n,**k): k={'title':k.pop('title'),'format':'3.0','target':k.pop('target',2),**k}; k.setdefault('down',[0,0,-1]); k.setdefault('inputs',[]); T[n]=k
p50=[[17.68,17.68],[-17.68,17.68],[17.68,-17.68],[-17.68,-17.68]]
r6=[round(F1,1),round(F2,1),round(FX,1)]
SR=[(x,z) for x in(-29,29,54) for z in(10,30)]
t('t1_nasada',title='Nasada L1',body='nasada_1',seconds=3600,
  clamps=[dict(name='Wał J1',faces=[[0.5,15.04,20]])],
  forces=[dict(name='Ramię',faces=[[x+2.6,y,z] for x,z in SR for y in(-20,20)],newtons=[0,0,-round(F1,1)],through=[round(L1x),0,20],supports=False)],
  inputs=['nasada.wys','nasada.odstep','main.l1 + main.l2'])
t('t2_korpus_j1',title='Korpus osi J1',body='korpus_j1',seconds=3600,
  clamps=[dict(name=f'Śruba {i+1}',faces=[[-61,y+2.7,z]]) for i,(y,z) in enumerate([(-16,-78),(-16,-10),(66,-78),(66,-10),(66,13)])]+[dict(name='Płyta Z',faces=[[-67,25,-60]],rests=True)],
forces=[dict(name='Łożysko górne',faces=[[21.02,0,19]],newtons=[Fj1,0,0]),dict(name='Łożysko dolne',faces=[[21.02,0,-46]],newtons=[-Fj1,0,0]),dict(name='Ciężar ramienia',faces=[[19.5,0,16]],newtons=[0,0,-round(F1,1)])],
  inputs=['main.l1 + main.l2','korpus_j1.d_oprawy'])
sb=[[-185,-12],[-166,-12],[-185,48],[-166,48],[-92,-8],[-92,48]]
kol=[[-175,y+2.7,z] for y in(-115,-55) for z in(18,72)]+[[x+2.7,-38,z] for x in(-140,-120) for z in(18,72)]
t('t3_siodlo',title='Siodło górne',body='siodlo_g',seconds=3600,
  clamps=[dict(name='Śruby M6',faces=[[x+3.2,y,45] for x,y in sb]),dict(name='Płyta X',faces=[[-175,20,0]],rests=True)],
  forces=[dict(name='Robot',faces=kol,newtons=[0,0,-round(FX,1)],through=[48,-101,40],supports=False)],
  inputs=['siodlo.wysokosc','siodlo.scianka','main.l1 + main.l2'])
t('t4_plyta_x',title='Płyta wózków X',body='plyta_g',
  clamps=[dict(name='Wózek lewy',faces=[[x+2.2,y,5] for x in(-248,-222) for y in(17,43)]),dict(name='Wózek prawy',faces=[[x+2.2,y,5] for x in(-48,-22) for y in(17,43)])],
  forces=[dict(name='Robot',faces=[[x+3.2,y,5] for x,y in sb],newtons=[0,0,-round(FX,1)],through=[48,-101,50])],
  inputs=['plyta_x.grubosc','main.l1 + main.l2'])
Fc=round(MZ/100); ZB=[-505,-415,-335,-255,-170,10,190,270,350,430,505]
t('t5_blacha',title='Blacha kolumny pod szyną Z',body='blacha_kp',maxDeflection_mm=0.2,
  clamps=[dict(name='Śruby w rowkach profili',faces=[[2.5,y+2.7,z] for y in(-30,30) for z in ZB])],
  forces=[dict(name='Wózek górny',spot=[5,6,425],newtons=[Fc,0,-round(FZ/2)],supports=False),dict(name='Wózek dolny',spot=[5,6,325],newtons=[-Fc,0,-round(FZ/2)],supports=False)],
  inputs=['blacha_kolumny.grubosc','main.l1 + main.l2'])
t('t6_profil',title='Profil ramienia L1',body='profil_1l',
  clamps=[dict(name='Nasada J1',faces=[[x+3,y,z] for x,z in SR for y in(-3.2,3.2)])],
  forces=[dict(name='Połowa obciążenia',faces=[[320-x+3,y,z] for x,z in SR for y in(-3.2,3.2)],newtons=[0,0,-round(F1/2,1)],through=[round(L1x),0,20],supports=False)],
  inputs=['profil_ramienia.rozstaw'])
t('t16_zab',title='Ząb tacy z wydrukiem 1 kg',body='taca_l',maxDeflection_mm=1.5,
  clamps=[dict(name='Śruby M4',faces=[[x+1.6,0,0] for x in(7,21)]),dict(name='Gniazdo w korpusie',faces=[[14,0,-10],[14,0,10]],between={'x':[0,28]})],
  forces=[dict(name='Pół arkusza z wydrukiem',faces=[[180,0,10]],newtons=[0,0,-round(1.39*g*D/2,1)],supports=False)],
  inputs=['zab_tacy.grubosc','wydruk.grams'])
t('t7_koncowka',title='Końcówka L1, oś J2',body='koncowka_1',seconds=3600,
  clamps=[dict(name='Śruby rur',faces=[[-x+2.6,y,z] for x,z in SR for y in(-23,23)])],
  forces=[dict(name='Łożysko górne',faces=[[21.02,0,36]],newtons=[Fj2,0,0],supports=False),dict(name='Łożysko dolne',faces=[[21.02,0,3]],newtons=[-Fj2,0,0],supports=False),dict(name='Ciężar L2',faces=[[19.5,0,33]],newtons=[0,0,-round(F2,1)],supports=False)],
  inputs=['main.l2','koncowka.wys'])
t('t8_podajnik',title='Korpus podajnika',body='korpus',seconds=3600,
  clamps=[dict(name='Śruby M6',faces=[[x+4,y,41] for x,y in p50]),dict(name='Kołnierz J3',faces=[[20,-14,45]],rests=True)],
  forces=[dict(name='Taca z wydrukiem',faces=[[0,20.15,-44],[0,-20.15,-44],[-13,0,-33.85],[-13,0,-54.15]],newtons=[0,0,-35],through=[190,0,-10],supports=False)],
  inputs=['wydruk.grams','arkusz.grams'])
t('t9_zabierak',title='Zabierak, 18 N i 15 N',body='zabierak',seconds=60,
  clamps=[dict(name='Śruby M3',faces=[[x,y+1.7,-18] for x in(-10,10) for y in(0,20)]),dict(name='Wózek',faces=[[-5,3,-21]],rests=True)],
  forces=[dict(name='Kołki',faces=[[21,50,-18],[21,-50,-18]],newtons=[15,0,-18],through=[17,0,-9],supports=False)],inputs=[])
t('t10_nakladka',title='Nakładka stopki, 18 N',body='nakladka_r',
  clamps=[dict(name='Śruby arkusza',faces=[[7.6,-50,1],[7.6,50,1]])],
  forces=[dict(name='Kołki',faces=[[x+1.6,y,1] for x in(-6,-19) for y in(-30,30)],newtons=[-15,0,18],through=[-12.7,0,-8],supports=False)],inputs=['nakladka.grubosc','arkusz.grubosc'])
t('t11_kolnierz',title='Kołnierz J3',body='kolnierz',seconds=3600,
  clamps=[dict(name='Wał J3',faces=[[0,10.05,20]])],
  forces=[dict(name='Podajnik',faces=[[x+3.3,y,5] for x,y in p50],newtons=[0,0,-round(3.06*g*D,1)],through=[111,0,-45],supports=False)],inputs=['wydruk.grams','arkusz.grams'])
t('t12_wspornik_x',title='Wspornik silnika X',body='wspornik_x',seconds=60,
  clamps=[dict(name=f'Śruba {i+1}',faces=[[x+2.7,y,8]]) for i,(x,y) in enumerate([(-262,-22),(-206,-22),(-206,56),(-262,56)])]+[dict(name='Płyta X',faces=[[-235,0,0]],rests=True)],
  forces=[dict(name='Pas przy zablokowaniu',faces=[[-306+a+2.6,42,12+b] for a in(-23.57,23.57) for b in(-23.57,23.57)],newtons=[-150,0,0],through=[-306,57.5,12],supports=False)],inputs=[])
t('t13_nakretka',title='Oprawa nakrętki Z',body='oprawa_nakretki',seconds=60,
  clamps=[dict(name='Śruba 1',faces=[[-90,0.7,-32]]),dict(name='Śruba 2',faces=[[-90,0.7,2]]),dict(name='Płyta Z',faces=[[-77,0,-20]],rests=True)],
  forces=[dict(name='Napęd zablokowany',faces=[[-85,-60,-42]],newtons=[0,0,300],through=[-85,-46,-42],supports=False)],inputs=[])
t('t14_zderzak',title='Najazd na zderzak',body='kotwa_p',seconds=0,
  clamps=[dict(name=f'Wkręt {i+1}',faces=[[x+2.7,y,5]]) for i,(x,y) in enumerate([(51,84),(9,84)])]+[dict(name='Śruba M8',faces=[[40.25,27,5]],between={'z':[0,10]}),dict(name='Blat',faces=[[30,20,0],[30,80,0]],rests=True)],
  forces=[dict(name='Baza 23 kg, 0.5 m/s',faces=[[12,20,40]],newtons=[700,0,0],supports=False),dict(name='Napięcie śruby M8',faces=[[42.5,27,46]],newtons=[0,0,-2000],supports=False)],inputs=[])
legs=[(x,y) for x in(-2400,-800,800,2400) for y in(285,850)]
t('t15_blat',title='Blat pod robotem',body='blat',maxDeflection_mm=2.0,
  clamps=[dict(name=f'Noga {i+1}',faces=[[x,y,-16]],between=dict(x=[x-35,x+35],y=[y-35,y+35])) for i,(x,y) in enumerate(legs)],
  forces=[dict(name='Wózek lewy',spot=[-100,30,16],newtons=[0,0,20]),dict(name='Wózek prawy',spot=[100,30,16],newtons=[0,0,-300])],
  inputs=['main.wneka_nog','blat.grubosc'])
only=sys.argv[2:] 
for n,d in T.items():
    if not only or n in only: json.dump(d,open(f'{sys.argv[1]}/{n}.test.txt','w'),ensure_ascii=False,indent=1)
print(*T)
