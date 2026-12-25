#!/usr/bin/env python3
"""Zapisuje definicje testów wytrzymałościowych. Obciążenia z masy.py (najgorsza pozycja każdej osi),
ładunek 1.48 kg (wydruk 1 kg, płyta H2D, zaczep), współczynnik dynamiczny 1.25. Użycie: testy.py KATALOG_PROJEKTU [nazwy]"""
import json,sys
D=1.25; g=9.81; LAD=1.48
F1=8.96*g*D; M1=45.9e3*D; L1x=M1/F1    # J1: siła i moment (pełny wysięg w głąb)
F2=6.59*g*D; M2=22.5e3*D               # J2
F3=4.55*g*D; M3=8.5e3*D                # J3
FX=27.12*g*D; CX=[-43,-197]            # cały robot na płycie X i jego środek masy (otwieranie drzwi, najdalej od stołu)
FZ=11.87*g*D; MZ=54.5e3*D              # wózek Z
Fj1=round(M1/90); Fj2=round(M2/35); Fj3=round(M3/35)   # pary sił na łożyskach, rozstaw 90 i 35
MP=5.8e3*D; FS=round(MP/65)            # moment na osi pochylenia przy przejeździe i siła na śrubie prostowania, ramię 65
FN=round(0.25*5/0.00637*.92)           # posuw zablokowany: prąd silnika ograniczony do 60 % (0.25 Nm), przekładnia 5:1, koło 12.73; prostowanie wymaga 130 N
UN=30.; WY=30.; DO=60.                 # chwytak: uniesienie i wyciągnięcie 2 x wartość zmierzona na MK4, docisk szczęk [N]
SP=106.                                # dwie sprężyny szczęki górnej [N]
OP=157.                                # jedna śruba 15 stopni przy odrywaniu: 16 Nm na ramieniu 51, dwie śruby
T={}
mm=lambda v:f'{v:g} mm' if v else 0
def P(p): return [mm(round(v,3)) for v in p]
def t(n,**k):
    k={'title':k.pop('title'),'format':'5.0','target':k.pop('target',2),**k}; k.setdefault('down',[0,0,-1]); k.setdefault('inputs',[])
    if 'czas' in k: k['loadDuration']=k.pop('czas')
    if 'maks' in k: k['maxDeflection']=mm(k.pop('maks'))
    for c in k['clamps']+k['forces']:
        if 'faces' in c: c['faces']=[P(f) for f in c['faces']]
        for a in('spot','through'):
            if a in c: c[a]=P(c[a])
        if 'between' in c: c['between']={x:P(v) for x,v in c['between'].items()}
        if 'N' in c: c['force']=[f'{round(v,1):g} N' if v else 0 for v in c.pop('N')]
        if 'Nm' in c: c['torque']=[f'{v:g} N m' if v else 0 for v in c.pop('Nm')]
    for c in k['forces']: c.setdefault('supports',False)
    T[n]=k
H='3600 s'; M='60 s'
def siatka(cx,cy,dx,dy): return [(cx+i*dx/2,cy+j*dy/2) for i in(-1,1) for j in(-1,1)]
p50=siatka(0,0,35.36,35.36); SR=[(x,z) for x in(-29,29,54) for z in(10,30)]
LL='main.l1 + main.l2'
# ===== PRZEGUBY =====
t('t1_nasada',title='Nasada L1',body='nasada_1',czas=H,clamps=[dict(name='Wał J1',faces=[[0.5,15.04,20]])],
  forces=[dict(name='Ramię',faces=[[x+2.6,y,z] for x,z in SR for y in(-20,20)],N=[0,0,-F1],through=[L1x,0,20])],inputs=['nasada.wys','nasada.odstep',LL])
LEB=[(-42,0,0)]
t('t2_korpus_j1',title='Korpus J1, tylna połówka',body='korpus_j1',czas=H,
  clamps=[dict(name=f'Śruba {i+1}',faces=[[40,y+3.2,z]]) for i,(y,z) in enumerate((y,z) for y in(-31,31) for z in(14,-40,-82))]+[dict(name='Płyta Z',faces=[[67,0,-10]],rests=True)],
  forces=[dict(name='Łożysko górne',faces=[[21.02,0,16.5]],N=[0,Fj1,0]),dict(name='Łożysko dolne',faces=[[21.02,0,-73.5]],N=[0,-Fj1,0]),dict(name='Ciężar ramienia',faces=[[20,0,13]],N=[0,0,-F1])],inputs=[LL,'korpus_j1.loz'])
t('t2b_pokrywa_j1',title='Korpus J1, przednia połówka',body='pokrywa_j1',czas=H,
  clamps=[dict(name=f'Śruba {i+1}',faces=[[-45,20,-15]],between={'y':[y-8,y+8],'z':[z-8,z+8]}) for i,(y,z) in enumerate((y,z) for y in(-31,31) for z in(14,-40,-82))],
  forces=[dict(name='Łożysko górne',faces=[[-21.02,0,16.5]],N=[-43.1e3*D/90,0,0])],inputs=[LL,'pokrywa_j1.loz'])
S6=[[185,-12],[166,-12],[185,48],[166,48],[92,-8],[92,48]]
kol=[[175,y+3,z] for y in(-155,-95) for z in(18,72)]+[[x+3,-76,z] for x in(120,140) for z in(18,72)]
t('t3_siodlo',title='Siodło górne',body='siodlo_g',czas=H,
  clamps=[dict(name='Śruby M6',faces=[[x+3.2,y,20] for x,y in S6]),dict(name='Płyta X',faces=[[175,20,0]],rests=True)],
  forces=[dict(name='Robot',faces=kol,N=[0,0,-FX],through=[*CX,40])],inputs=['siodlo.wysokosc','siodlo.scianka',LL])
t('t4_plyta_x',title='Płyta wózków X',body='plyta_g',
  clamps=[dict(name=n,faces=[[x+2.45,y,2.5] for x in xs for y in(17,43)]) for n,xs in(('Wózek lewy',(22,48)),('Wózek prawy',(222,248)))],
  forces=[dict(name='Robot, połowa na każdą z dwóch płyt',faces=[[x+3.2,y,2.5] for x,y in S6],N=[0,0,-FX/2],through=[*CX,50])],inputs=['plyta_x.grubosc',LL])
Fc=MZ/100; ZB=[-505,-415,-335,-255,-170,10,190,270,350,430,505]
t('t5_blacha',title='Blacha kolumny pod szyną Z',body='blacha_kp',maks=0.2,
  clamps=[dict(name='Śruby w rowkach profili',faces=[[2.5,y+2.7,z] for y in(-30,30) for z in ZB])],
  forces=[dict(name='Wózek górny',spot=[0,6,425],N=[-Fc,0,-FZ/2]),dict(name='Wózek dolny',spot=[0,6,325],N=[Fc,0,-FZ/2])],inputs=['blacha_kolumny.grubosc',LL])
t('t6_profil',title='Profil ramienia L1',body='profil_1l',
  clamps=[dict(name='Nasada J1',faces=[[x+3,y,z] for x,z in SR for y in(-3.2,3.2)])],
  forces=[dict(name='Połowa obciążenia',faces=[[320-x+3,y,z] for x,z in SR for y in(-3.2,3.2)],N=[0,0,-F1/2],through=[L1x,0,20])],inputs=['profil_1l.rozstaw'])
OTW=[[-x+2.6,y,z] for x,z in SR for y in(23,)]
t('t7_koncowka',title='Końcówka L1, połówka, oś J2',body='koncowka_1l',czas=H,clamps=[dict(name='Śruby profili',faces=OTW)],
  forces=[dict(name='Łożysko górne',faces=[[0,21.02,33.5]],N=[Fj2/2,0,0]),dict(name='Łożysko dolne',faces=[[0,21.02,-1.5]],N=[-Fj2/2,0,0]),dict(name='Ciężar L2',faces=[[0,20,30]],N=[0,0,-F2/2])],inputs=['main.l2','koncowka.wys'])
t('t7b_koncowka_bok',title='Końcówka L1, L2 pod kątem prostym',body='koncowka_1l',czas=H,
  clamps=[dict(name='Śruby profili',faces=OTW),dict(name='Profil',faces=[[0,25.9,15]],rests=True)],
  forces=[dict(name='Łożysko górne',faces=[[0,21.02,33.5]],N=[0,Fj2,0]),dict(name='Ciężar L2',faces=[[0,20,30]],N=[0,0,-F2/2])],inputs=['main.l2','koncowka.wys'])
t('t11_kolnierz',title='Kołnierz J3',body='kolnierz',czas=H,clamps=[dict(name='Wał J3',faces=[[0,10.05,20]])],
  forces=[dict(name='Widły',faces=[[x+3.3,y,8] for x,y in p50],N=[0,0,-F3],through=[M3/F3,0,-45])],inputs=['wydruk_r.mass','arkusz_r.mass'])
t('t29_kolo',title='Koło zębate J1 przy pełnym momencie silnika, 11 Nm',body='kolo_j1',czas=M,clamps=[dict(name=f'Śruba {i+1}',faces=[[x+2.2,y,14]]) for i,(x,y) in enumerate(siatka(0,0,39.6,39.6))],
  forces=[dict(name='Moment z pasa',faces=[[0,34,22]],Nm=[0,0,11]),*[dict(name=f'Najmocniej obciążony ząb, 1/6 siły, {i+1}',spot=[0,42.5,z],N=[21.5,0,0]) for i,z in enumerate((8.5,18))]],inputs=['kolo_j1.zeby'])
# ===== CHWYTAK =====
bel=[[0,20.15,-44],[0,-20.15,-44],[-13,0,-33.85],[-13,0,-54.15]]; POL=(-60,-15,26)
t('t8_podajnik',title='Korpus: przejazd z płytą H2D, 0 stopni',body='korpus',czas=H,clamps=[dict(name='Oś pochylenia',faces=[[-35+6.02,y,17] for y in(-30,30)])],
  forces=[dict(name='Płyta na zębach tacy',faces=[[-3,y,-20.15] for y in(-90,90)],N=[0,0,-LAD*g*D],through=[242,0,-10]),
    dict(name='Belka i posuw',faces=bel,N=[0,0,-18],through=[60,0,-44]),dict(name='Śruba prostowania przez pas posuwu',faces=[[-62+a,23,-41.3+b] for a in(-15.5,15.5) for b in(-17.25,17.25)],N=[FS*65/58.3,0,0])],inputs=['wydruk_r.mass','arkusz_r.mass'])
t('t23_oparcie',title='Korpus na śrubach 15 stopni, odrywanie płyty',body='korpus',czas=M,clamps=[dict(name='Oś pochylenia',faces=[[-35+6.02,y,17] for y in(-30,30)])],
  forces=[dict(name=f'Śruba {n}',spot=[-86.4,y,-5],N=[0,0,-OP]) for n,y in(('lewa',30),('prawa',-30))]+[dict(name='Belka z płytą',faces=bel,N=[0,0,-59],through=[230,0,-44])])
t('t24_widly',title='Widły pochylenia, odrywanie płyty',body='widelki',czas=M,
  clamps=[dict(name='Śruby M6 kołnierza',faces=[[x+4,y,40] for x,y in p50]),dict(name='Kołnierz J3',faces=[[0,20,45]],rests=True)],
  forces=[dict(name='Śruby 15 stopni',faces=[[-86.4+4,y,39] for y in(-30,30)],N=[0,0,2*OP]),dict(name='Oś pochylenia w widłach',faces=[[-35+5.15,y,17] for y in(-45,45)],N=[0,0,-(2*OP+59)/2]),dict(name='Oś przez policzki',faces=[[x+3.2,y,39] for x in POL for y in(-43,43)],N=[0,0,-(2*OP+59)/2],through=[-35,0,39])],inputs=['wydruk_r.mass','arkusz_r.mass'])
t('t22_policzek',title='Policzek: posuw zablokowany na śrubie',body='policzek_l',maks=0.6,
  clamps=[dict(name='Śruby M5',faces=[[x+2.75,-2.5,39] for x in POL]),dict(name='Oś pochylenia',faces=[[-35+5.05,-2.5,17]])],
  forces=[dict(name='Klocek śruby',faces=[[-35+2.75,-2.5,z] for z in(-38,-58)],N=[-FN,0,0],through=[-20,-10.5,-48])],inputs=['policzek_l.grubosc'])
t('t25_klocek',title='Klocek śruby prostowania, posuw zablokowany',body='klocek',czas=M,
  clamps=[dict(name=f'Śruba M5 {i+1}',faces=[[-35+3.2,46,z]]) for i,z in enumerate((-38,-58))]+[dict(name='Policzek',faces=[[-26,50,-49]],rests=True)],
  forces=[dict(name='Nakrętka M6',faces=[[-41.6,44.5,-43.9],[-41.6,44.5,-52]],N=[-FN,0,0])])
t('t26_popychacz',title='Popychacz, posuw zablokowany',body='popychacz',czas=M,
  clamps=[dict(name=f'Śruba M4 {i+1}',faces=[[x+2.8,54.6,-26]]) for i,x in enumerate((4,19))]+[dict(name='Nośnik',faces=[[12,50.5,-21]],rests=True)],
  forces=[dict(name='Śruba prostowania przez kowadełko',faces=[[-42.8,44.5,-40],[-40,44.5+2.8,-48]],N=[FN,0,0],through=[-45,44.5,-48])])
t('t28_nosnik',title='Nośnik szczęk, posuw zablokowany',body='nosnik',
  clamps=[dict(name='Śruby wózka',faces=[[x+1.7,y,-18.5] for x in(-10,10) for y in(0,20)])],
  forces=[dict(name='Popychacz',faces=[[x+2.25,54.6,-19.5] for x in(4,19)],N=[FN,0,0],through=[-45,44.5,-48])],inputs=['nosnik_szczek.grubosc'])
st=[[31,y,-1.5] for y in(-50,50)]
t('t9_szczeka_dolna',title='Szczęka dolna: docisk 60 N, uniesienie i wyciągnięcie po 30 N',body='szczeka_d',czas='600 s',
  clamps=[dict(name='Śruby nośnika i wózka',faces=[[x+r,y,-13] for x,y,r in((-4,-57,1.7),(29,-57,2.1),(-4,57,1.7),(29,57,2.1),(-10,0,1.7),(-10,20,1.7),(10,0,1.7),(10,20,1.7))]),dict(name='Nośnik szczęk',faces=[[3,-15,-16]],rests=True)],
  forces=[dict(name='Płyta na gumie',faces=st,N=[WY,0,-DO-UN]),dict(name='Oś szczęki',faces=[[8,y,0.55] for y in(-60.2,60.2)],N=[0,0,SP+DO])],inputs=['wydruk_r.mass'])
OPR=[[x+1.7,y,6] for x in(1.2,14.8) for y in(-48,48)]
t('t10_szczeka_gorna',title='Szczęka górna zamknięta: sprężyny 106 N',body='szczeka_g',clamps=[dict(name='Oprawki osi',faces=OPR)],
  forces=[dict(name=f'Sprężyna {i+1}',spot=[-5,y,3.5],N=[0,0,SP/2]) for i,y in enumerate((-33.5,33.5))]+[dict(name=f'Płyta na gumie {i+1}',spot=[31,y,3.5],N=[WY/4,0,DO/2]) for i,y in enumerate((-50,50))])
t('t12_szczeka_gorna_otw',title='Szczęka górna otwierana serwem',body='szczeka_g',maks=1.5,clamps=[dict(name='Oprawki osi',faces=OPR)],
  forces=[dict(name=f'Sprężyna {i+1}',spot=[-5,y,3.5],N=[0,0,87]) for i,y in enumerate((-33.5,33.5))]+[dict(name='Cięgno serwa',faces=[[-7+1.8,-70.5,6]],N=[0,0,-150])])
t('t21_oprawka',title='Oprawka osi szczęki, najgorsza strona 110 N',body='oprawka_1',czas='600 s',clamps=[dict(name='Nakrętki M3',faces=[[x+2.4,0,-2.7] for x in(-6.8,6.8)])],forces=[dict(name='Oś',faces=[[0,0,-2.6]],N=[0,0,-110])])
t('t16_zab',title='Ząb tacy z wydrukiem 1 kg',body='taca_l',maks=2,
  clamps=[dict(name='Śruby M4',faces=[[x+1.6,0,0] for x in(7,21)]),dict(name='Gniazdo w korpusie',faces=[[14,0,-10],[14,0,10]],between={'x':[0,28]})],
  forces=[dict(name='Pół arkusza z wydrukiem',spot=[258,0,10],N=[0,0,-LAD*g*D/2])],inputs=['zab_tacy.grubosc','wydruk_r.mass'])
t('t17_hak',title='Hak na zębie: drzwi 20 N wzdłuż, 5 N w bok',body='taca_l',maks=6,
  clamps=[dict(name='Śruby M4',faces=[[x+1.6,0,0] for x in(7,21)]),dict(name='Gniazdo w korpusie',faces=[[14,-2.5,0],[14,2.5,0]],between={'x':[0,28]})],forces=[dict(name='Ucho drzwi',faces=[[340,0,-20]],N=[20,5,0])],inputs=['zab_tacy.grubosc'])
t('t18_ucho',title='Ucho na drzwiach, 20 N i 5 N',body='ucho_x1',czas='600 s',clamps=[dict(name='Taśma VHB',faces=[[-27,1,12]])],forces=[dict(name='Hak',faces=[[22,16,0]],N=[5,20,0])])
t('t19_zaczep',title='Zaczep płyty, 30 N i 30 N',body='zaczep_r',
  clamps=[dict(name='Śruby do płyty',faces=[[7.6,y,1] for y in(-50,50)]),dict(name='Płyta',faces=[[6,0,0.5]],between={'x':[0.5,11]},rests=True)],
  forces=[dict(name=f'Szczęki {i+1}',spot=[-11,y,0.5],N=[-WY/2,0,UN/2]) for i,y in enumerate((-50,50))],inputs=['zaczep.grubosc'])
# ===== NAPĘDY I STOJAKI =====
t('t20_silnik_x',title='Płyta silnika X, zablokowany napęd',body='plyta_mx',clamps=[dict(name='Śruby M6',faces=[[x+3.2,y,2.5] for x,y in S6[:5]])],
  forces=[dict(name='Naciąg pasa na kole',faces=[[238+a+2.55,-25+b,.8] for a in(-23.57,23.57) for b in(-23.57,23.57)],N=[0,-300,-10],through=[238,-25,15]),dict(name='Rolki',faces=[[x+2.05,-6.9,2.5] for x in(266,210)],N=[0,300,0],through=[238,-6.9,15])],inputs=['plyta_silnika_x.grubosc'])
t('t13_nakretka',title='Oprawa nakrętki Z',body='oprawa_nakretki',czas=M,
  clamps=[dict(name=f'Śruba {i+1}',faces=[[90,y+2.7,z]]) for i,(y,z) in enumerate(((-2,-32),(-2,2),(-26,-15)))]+[dict(name='Płyta Z',faces=[[77.1,-20,-20]],rests=True)],
  forces=[dict(name='Napęd zablokowany',faces=[[85,-55,-54]],N=[0,0,300],through=[85,-46,-54])])
# siły w t14 ustawił użytkownik w modelu (1.28 x wartość wyliczona); teraz pokrywają bazę 27 kg z zapasem 13 %
t('t14_zderzak',title='Najazd na zderzak (edited)',body='kotwa_l',czas=0,
  clamps=[dict(name=f'Wkręt {i+1}',faces=[[x+2.75,y,5]]) for i,(x,y) in enumerate([(51,84),(9,84)])]+[dict(name='Śruba M8',faces=[[40.25,27,5]],between={'z':[0,10]}),dict(name='Blat',faces=[[30,70,0]],rests=True)],
  forces=[dict(name='Baza 27 kg, 0.5 m/s',faces=[[12,20,40]],N=[896,0,0]),dict(name='Napięcie śruby M8',faces=[[42.5,27,46]],N=[0,0,-2560])])
t('t30_polka',title='Półka odkładcza, 5 kg',body='polka_1l',czas='12 h',clamps=[dict(name='Blat',faces=[[100,2.6,0]],rests=True),dict(name='Wkręty',faces=[[x-2.3,111,3] for x in(45,197)])],
  forces=[dict(name='5 kg na środku',spot=[128,66,88],N=[0,0,-49])],inputs=['polka_1l.wysokosc','polka_1l.szerokosc'])
if __name__=='__main__':
    only=sys.argv[2:]
    for n,d in T.items():
        if not only or n in only: json.dump(d,open(f'{sys.argv[1]}/{n}.test.txt','w'),ensure_ascii=False,indent=1)
    print(*T)
