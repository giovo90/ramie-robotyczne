#!/usr/bin/env python3
"""Zapisuje definicje testów wytrzymałościowych. Obciążenia z masy.py (pełny wysięg i pozycja przed krawędzią),
ładunek 1.48 kg (wydruk 1 kg, płyta H2D, zaczep), współczynnik dynamiczny 1.25. Użycie: testy.py KATALOG_PROJEKTU"""
import json,sys
D=1.25; g=9.81
LAD=1.48
F1=7.69*g*D; L1x=39.6e3*D/F1          # J1: siła i ramię
F2=5.60*g*D; L2x=19.0e3*D/F2          # J2
FX=24.7*g*D; CX=[69,-134]             # cały robot na płycie X i jego środek masy w układzie płyty
FZ=10.34*g*D; MZ=47.5e3*D              # wózek Z
Fj1=round(39.6e3*D/66); Fj2=round(19.0e3*D/33); Fo2=round(22.4e3*D/33)   # pary sił na łożyskach
UN=30.; WY=30.; DO=60.                # chwytak: uniesienie i wyciągnięcie 2 x wartość zmierzona na MK4, docisk szczęk [N]
SP=106.                               # dwie sprężyny szczęki górnej [N]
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
kol=[[-175,y+2.7,z] for y in(-155,-95) for z in(18,72)]+[[x+2.7,-76,z] for x in(-140,-120) for z in(18,72)]
t('t3_siodlo',title='Siodło górne',body='siodlo_g',seconds=3600,
  clamps=[dict(name='Śruby M6',faces=[[x+3.2,y,45] for x,y in sb]),dict(name='Płyta X',faces=[[-175,20,0]],rests=True)],
  forces=[dict(name='Robot',faces=kol,newtons=[0,0,-round(FX,1)],through=[*CX,40],supports=False)],
  inputs=['siodlo.wysokosc','siodlo.scianka','main.l1 + main.l2'])
t('t4_plyta_x',title='Płyta wózków X',body='plyta_g',
  clamps=[dict(name='Wózek lewy',faces=[[x+2.2,y,5] for x in(-248,-222) for y in(17,43)]),dict(name='Wózek prawy',faces=[[x+2.2,y,5] for x in(-48,-22) for y in(17,43)])],
  forces=[dict(name='Robot',faces=[[x+3.2,y,5] for x,y in sb],newtons=[0,0,-round(FX,1)],through=[*CX,50])],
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
t('t16_zab',title='Ząb tacy z wydrukiem 1 kg',body='taca_l',maxDeflection_mm=2.0,
  clamps=[dict(name='Śruby M4',faces=[[x+1.6,0,0] for x in(7,21)]),dict(name='Gniazdo w korpusie',faces=[[14,0,-10],[14,0,10]],between={'x':[0,28]})],
  forces=[dict(name='Pół arkusza z wydrukiem',spot=[258,0,10],newtons=[0,0,-round(LAD*g*D/2,1)],supports=False)],
  inputs=['zab_tacy.grubosc','wydruk.grams'])
t('t7_koncowka',title='Końcówka L1, oś J2',body='koncowka_1',seconds=3600,
  clamps=[dict(name='Śruby rur',faces=[[-x+2.6,y,z] for x,z in SR for y in(-23,23)])],
  forces=[dict(name='Łożysko górne',faces=[[21.02,0,36]],newtons=[Fj2,0,0],supports=False),dict(name='Łożysko dolne',faces=[[21.02,0,3]],newtons=[-Fj2,0,0],supports=False),dict(name='Ciężar L2',faces=[[19.5,0,33]],newtons=[0,0,-round(F2,1)],supports=False)],
  inputs=['main.l2','koncowka.wys'])
t('t7b_koncowka_odrywanie',title='Końcówka L1, odrywanie płyty (18 N, chwilowo)',body='koncowka_1',seconds=60,
  clamps=[dict(name='Śruby rur',faces=[[-x+2.6,y,z] for x,z in SR for y in(-23,23)])],
  forces=[dict(name='Łożysko górne',faces=[[21.02,0,36]],newtons=[Fo2,0,0],supports=False),dict(name='Łożysko dolne',faces=[[21.02,0,3]],newtons=[-Fo2,0,0],supports=False),dict(name='Ciężar L2',faces=[[19.5,0,33]],newtons=[0,0,-round(F2,1)],supports=False)],inputs=[])
FR=round(5.7e3*D/90)                  # rolka krzywki przy cofniętym posuwie: moment 5,7 Nm wokół osi pochylenia na ramieniu 90 mm
bel=[[0,20.15,-44],[0,-20.15,-44],[-13,0,-33.85],[-13,0,-54.15]]
t('t8_podajnik',title='Korpus: przejazd z płytą H2D, 0 stopni',body='korpus',seconds=3600,
  clamps=[dict(name='Oś pochylenia',faces=[[-35+6.02,y,17] for y in(-30,30)])],
  forces=[dict(name='Płyta na zębach tacy',faces=[[-3,y,-20.15] for y in(-90,90)],newtons=[0,0,-round(LAD*g*D,1)],through=[242,0,-10],supports=False),dict(name='Belka: rolka krzywki minus ciężar',faces=bel,newtons=[0,0,FR-18],through=[70,40,-44],supports=False)],
  inputs=['wydruk.grams','arkusz.grams'])
t('t23_oparcie',title='Korpus na oparciu 15 stopni, odrywanie płyty',body='korpus',seconds=60,
  clamps=[dict(name='Oś pochylenia',faces=[[-35+6.02,y,17] for y in(-30,30)])],
  forces=[dict(name='Oparcie lewe',spot=[-3,52.5,-26],newtons=[0,0,140],supports=False),dict(name='Oparcie prawe',spot=[-3,-52.5,-26],newtons=[0,0,140],supports=False),dict(name='Belka z płytą',faces=bel,newtons=[0,0,-36],through=[270,0,-44],supports=False)],inputs=[])
t('t22_krzywka',title='Policzek z krzywką, rolka przy cofniętym posuwie',body='policzek_l',
  clamps=[dict(name='Śruby M5',faces=[[x+2.75,-2.5,39] for x in(-42,-5,26)]),dict(name='Oś pochylenia',faces=[[-35+5.05,-2.5,17]])],
  forces=[dict(name='Rolka',faces=[[55,-2.5,-46]],newtons=[0,0,-FR],supports=False)],inputs=['policzek_l.grubosc'])
t('t24_widly',title='Widły pochylenia, odrywanie płyty H2D',body='widelki',seconds=600,
  clamps=[dict(name='Śruby M6 kołnierza',faces=[[x+4,y,40] for x,y in p50]),dict(name='Kołnierz J3',faces=[[0,0,45]],rests=True)],
  forces=[dict(name='Policzki',faces=[[x+3.2,y,39] for x in(-42,-5,26) for y in(-43,43)],newtons=[0,0,-round(3.84*g*D,1)],through=[186,0,0],supports=False)],inputs=['wydruk.grams','arkusz.grams'])
t('t25_nosnik',title='Nośnik szczęk: rolka krzywki',body='nosnik',
  clamps=[dict(name='Śruby wózka',faces=[[x+1.7,y,-18.5] for x in(-10,10) for y in(0,20)])],
  forces=[dict(name='Wspornik rolki',faces=[[x+2.25,43.5,-18.5] for x in(7,23)],newtons=[0,0,FR],through=[15,52.5,-38],supports=False)],inputs=['nosnik_szczek.grubosc'])
t('t26_wspornik_rolki',title='Wspornik rolki krzywki',body='wsp_rolki',seconds=3600,
  clamps=[dict(name='Śruby M4',faces=[[x+2.8,43.5,-26] for x in(7,23)]),dict(name='Nośnik',faces=[[15,43.5,-21]],rests=True)],
  forces=[dict(name='Rolka',faces=[[15+2.6,43.5,-38]],newtons=[0,0,FR],through=[15,52.5,-38],supports=False)],inputs=[])
st=[[31,y,-1.5] for y in(-50,50)]
t('t9_szczeka_dolna',title='Szczęka dolna: docisk 60 N, uniesienie i wyciągnięcie po 30 N',body='szczeka_d',seconds=600,
  clamps=[dict(name='Śruby nośnika i wózka',faces=[[x+1.7,y,-13] for x,y in((-4,-57),(29,-57),(-4,57),(29,57),(-10,0),(-10,20),(10,0),(10,20))]),dict(name='Nośnik szczęk',faces=[[5,10,-16]],rests=True)],
  forces=[dict(name='Płyta na gumie',faces=st,newtons=[WY,0,-DO-UN],supports=False),dict(name='Oś szczęki',faces=[[8,y,0.55] for y in(-60.2,60.2)],newtons=[0,0,SP+DO],supports=False)],inputs=['wydruk.grams'])
t('t10_szczeka_gorna',title='Szczęka górna zamknięta: sprężyny 106 N',body='szczeka_g',
  clamps=[dict(name='Oprawki osi',faces=[[x+1.7,y,6] for x in(1.2,14.8) for y in(-48,48)])],
  forces=[dict(name='Sprężyna 1',spot=[-5,-33.5,3.5],newtons=[0,0,SP/2],supports=False),dict(name='Sprężyna 2',spot=[-5,33.5,3.5],newtons=[0,0,SP/2],supports=False),dict(name='Płyta na gumie 1',spot=[31,-50,3.5],newtons=[WY/4,0,DO/2],supports=False),dict(name='Płyta na gumie 2',spot=[31,50,3.5],newtons=[WY/4,0,DO/2],supports=False)],inputs=[])
t('t12_szczeka_gorna_otw',title='Szczęka górna otwierana serwem',body='szczeka_g',
  clamps=[dict(name='Oprawki osi',faces=[[x+1.7,y,6] for x in(1.2,14.8) for y in(-48,48)])],
  forces=[dict(name='Sprężyna 1',spot=[-5,-33.5,3.5],newtons=[0,0,87],supports=False),dict(name='Sprężyna 2',spot=[-5,33.5,3.5],newtons=[0,0,87],supports=False),dict(name='Cięgno serwa',faces=[[-7+1.8,-70.5,6]],newtons=[0,0,-150],supports=False)],maxDeflection_mm=1.5,inputs=[])
t('t21_oprawka',title='Oprawka osi szczęki, najgorsza strona 110 N',body='oprawka_1',seconds=600,
  clamps=[dict(name='Nakrętki M3',faces=[[x+2.4,0,-2.7] for x in(-6.8,6.8)])],
  forces=[dict(name='Oś',faces=[[0,0,-2.6]],newtons=[0,0,-110],supports=False)],inputs=[])
t('t17_hak',title='Hak na zębie: drzwi 20 N wzdłuż, 5 N w bok',body='taca_l',maxDeflection_mm=6,
  clamps=[dict(name='Śruby M4',faces=[[x+1.6,0,0] for x in(7,21)]),dict(name='Gniazdo w korpusie',faces=[[14,-2.5,0],[14,2.5,0]],between={'x':[0,28]})],
  forces=[dict(name='Ucho drzwi',faces=[[340,0,-20]],newtons=[20,5,0],supports=False)],inputs=['zab_tacy.grubosc'])
t('t18_ucho',title='Ucho na drzwiach, 20 N i 5 N',body='ucho_x1',seconds=600,
  clamps=[dict(name='Taśma VHB',faces=[[-27,1,12]])],
  forces=[dict(name='Hak',faces=[[22,16,0]],newtons=[5,20,0],supports=False)],inputs=[])
t('t19_zaczep',title='Zaczep płyty, 30 N i 30 N',body='zaczep_r',
  clamps=[dict(name='Śruby do płyty',faces=[[7.6,y,1] for y in(-50,50)]),dict(name='Płyta',faces=[[6,0,0.5]],between={'x':[0.5,11]},rests=True)],
  forces=[dict(name='Szczęki',spot=[-11,-50,0.5],newtons=[-WY/2,0,UN/2],supports=False),dict(name='Szczęki 2',spot=[-11,50,0.5],newtons=[-WY/2,0,UN/2],supports=False)],inputs=['zaczep.grubosc'])
t('t20_silnik_x',title='Płyta silnika X, zablokowany napęd',body='plyta_mx',
  clamps=[dict(name='Śruby M6',faces=[[x+3.2,y,2.5] for x,y in sb[:5]])],
  forces=[dict(name='Naciąg pasa na kole',faces=[[-238+a+2.55,-25+b,2.5] for a in(-23.57,23.57) for b in(-23.57,23.57)],newtons=[0,-300,-10],through=[-238,-25,15],supports=False),dict(name='Rolki',faces=[[x+2.55,-6.9,2.5] for x in(-266,-210)],newtons=[0,300,0],through=[-238,-6.9,15],supports=False)],inputs=['plyta_silnika_x.grubosc'])
t('t11_kolnierz',title='Kołnierz J3, odrywanie płyty H2D',body='kolnierz',seconds=600,
  clamps=[dict(name='Wał J3',faces=[[0,10.05,20]])],
  forces=[dict(name='Podajnik',faces=[[x+3.3,y,5] for x,y in p50],newtons=[0,0,-round(3.84*g*D,1)],through=[186,0,-45],supports=False)],inputs=['wydruk.grams','arkusz.grams'])
t('t13_nakretka',title='Oprawa nakrętki Z',body='oprawa_nakretki',seconds=60,
  clamps=[dict(name='Śruba 1',faces=[[-90,0.7,-32]]),dict(name='Śruba 2',faces=[[-90,0.7,2]]),dict(name='Płyta Z',faces=[[-77,0,-20]],rests=True)],
  forces=[dict(name='Napęd zablokowany',faces=[[-85,-60,-42]],newtons=[0,0,300],through=[-85,-46,-42],supports=False)],inputs=[])
t('t14_zderzak',title='Najazd na zderzak',body='kotwa_l',seconds=0,
  clamps=[dict(name=f'Wkręt {i+1}',faces=[[x+2.75,y,5]]) for i,(x,y) in enumerate([(51,84),(9,84)])]+[dict(name='Śruba M8',faces=[[40.25,27,5]],between={'z':[0,10]}),dict(name='Blat',faces=[[30,70,0]],rests=True)],
  forces=[dict(name='Baza 24 kg, 0.5 m/s',faces=[[12,20,40]],newtons=[700,0,0],supports=False),dict(name='Napięcie śruby M8',faces=[[42.5,27,46]],newtons=[0,0,-2000],supports=False)],inputs=[])
legs=[(x,y) for x in(-2400,-800,800,2400) for y in(285,850)]
t('t15_blat',title='Blat pod robotem',body='blat',maxDeflection_mm=2.0,
  clamps=[dict(name=f'Noga {i+1}',faces=[[x,y,-16]],between=dict(x=[x-35,x+35],y=[y-35,y+35])) for i,(x,y) in enumerate(legs)],
  forces=[dict(name='Wózek lewy',spot=[-100,30,16],newtons=[0,0,117]),dict(name='Wózek prawy',spot=[100,30,16],newtons=[0,0,-360])],
  inputs=['main.wneka_nog','blat.grubosc'])
only=sys.argv[2:] 
for n,d in T.items():
    if not only or n in only: json.dump(d,open(f'{sys.argv[1]}/{n}.test.txt','w'),ensure_ascii=False,indent=1)
print(*T)
