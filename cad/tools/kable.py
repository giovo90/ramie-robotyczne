"""Przewody w modelu: tor każdego odcinka w układzie części, z którą się porusza. zloz.py woła dodaj().
(nazwa, część nadrzędna, średnica, promień gięcia, przewody w środku, punkty)"""
K=[
('wiazka_x','plyta_g',9,9,'zasilanie 24 V, USB/serwis, STOP: prowadnik X do szafki',[(60,100,-85),(4,100,-85),(4,100,-113),(4,42,-113),(4,42,-205),(185,42,-205),(185,-54.5,-205)]),
('pinda_x','plyta_g',3.2,4,'czujnik pozycji X do wiązki',[(35,73,-109.5),(35,73,-122),(12,73,-122),(12,40,-122),(12,40,-198),(178,40,-198),(178,-54.5,-198)]),
('silnik_x','plyta_g',6,8,'silnik X i enkoder',[(238,-54,-150),(238,-80,-150),(238,-80,-210),(215.5,-80,-210)]),
('silnik_z','plyta_g',5,6,'silnik Z',[(107,-196,545),(128,-196,545),(128,-174,545),(128,-174,-100),(128,-174,-216),(166,-174,-216),(166,-165.5,-216)]),
('kranc_zg','plyta_g',2.4,3,'krańcówka górna Z',[(163.2,-173,348),(163.2,-173,338),(133.5,-173,338),(133.5,-173,-200),(170,-173,-200),(170,-165.5,-200)]),
('kranc_zd','plyta_g',2.4,3,'krańcówka dolna Z',[(163.2,-173,-478),(163.2,-173,-420),(163.2,-173,-365),(163.2,-165.5,-365)]),
('szafka_z','plyta_g',9,8,'silniki J1, J2, J3, posuw, serwo, czujniki: szafka do prowadnika Z',[(205,-148,-190),(205,-148,-14),(190,-181,-14),(190,-181,-52)]),
('glowna_j1','plyta_z',9,9,'wiązka ramienia, wchodzi w wał J1 od dołu',[(190,-107,-24),(190,-107,28),(75.5,-107,28),(75.5,-107,-110),(75.5,-60,-110),(0,-60,-110),(0,0,-110),(0,0,-83)]),
('silnik_j1','plyta_z',5,6,'silnik J1',[(83,-116,10),(83,-116,-66),(45,-116,-66),(45,-80,-66),(21.5,-80,-66)]),
('kranc_j1','plyta_z',2.4,4,'krańcówka J1',[(-67.5,-3,26.6),(-83.5,-3,26.6),(-83.5,-3,-104),(-8,-3,-104),(-8,-3,-83)]),
('l1','nasada_1',9,8,'wiązka ramienia wzdłuż L1',[(0,0,-128),(0,0,54),(110,0,54),(110,0,-8),(126,36,-8),(262,36,-8),(285,20,-26),('l1',0,-26),('l1',0,-8)]),
('silnik_j2','nasada_1',5,5,'silnik J2',[(134,36,-15),(134,36,-36),(134,0,-36),(168.5,0,-36)]),
('kranc_j2','nasada_1',2.4,4,'krańcówka J2',[('l1 + 67.5',16,43.6),('l1 + 76',16,43.6),('l1 + 76',16,-20),('l1 + 6',16,-20),('l1 + 6',3,-20),('l1 + 6',3,-12)]),
('l2','nasada_2',8,7,'silnik posuwu, serwo, czujniki wzdłuż L2 i przez wał J3',[(0,0,-72),(0,0,54),(62,0,54),(62,37,54),(222,37,54),(222,37,94),('l2',37,94),('l2',0,94),('l2',0,-62)]),
('silnik_j3','nasada_2',5,5,'silnik J3',[(214,20,44),(214,20,16),(214,0,16),(191.5,0,16)]),
('kranc_j3','nasada_2',2.4,4,'krańcówka J3',[('l2 + 67.5',16,43.6),('l2 + 76',16,43.6),('l2 + 76',16,102),('l2',10,102)]),
('narzedzie','korpus',7,6,'serwo i PINDA: wał J3 do prowadnika posuwu, luźna pętla na pochylenie 15°',[(0,0,46),(0,0,20),(20.5,0,20),(20.5,-24.3,20),(20.5,-24.3,-59),(20.5,-8,-59),(230,-8,-59),(230,-31,-59),(207,-31,-52)]),
('silnik_u','korpus',5,5,'silnik posuwu',[(20.5,-32.5,16),(20.5,-32.5,-38),(20.5,-55,-38),(-40.5,-55,-38)]),
('kranc_t0','widelki',2.4,3,'krańcówka 0°',[(16.5,-40.8,26.3),(16.5,-20,26.3),(16.5,-8,26.3)]),
('kranc_t15','widelki',2.4,3,'krańcówka 15°',[(-87,-7,27.2),(-47.2,-7,27.2),(-41,-7,30.8),(-20,-7,30.8),(-4,-4,30.8),(-4,-4,48)]),
('serwo','szczeka_d',4,4.5,'serwo',[(26,-67,-52),(36.5,-67,-52),(36.5,-46,-52),(20,-46,-52),(20,-46,-42.3)]),
('pinda','szczeka_d',3.2,4,'PINDA chwytaka, pod nośnikiem i nad belką',[(39.9,-37,-41),(39.9,-28.5,-41),(39.9,-28.5,-23.4),(39.9,64,-23.4),(39.9,64,-44),(31,72,-44),(31,72,-36.2)]),
]
def dlugosc(p,l=320.):
    v=lambda x:eval(x,{'l1':l,'l2':l}) if isinstance(x,str) else x
    return sum(sum((v(a)-v(b))**2 for a,b in zip(p,q))**.5 for p,q in zip(p,p[1:]))
def dodaj(kat,wstaw):
    for n,na,d,r,co,p in K:
        t=lambda x:x.replace('l1','l_').replace('l2','l_') if isinstance(x,str) else f'{x:g}'
        par='  param l_: length = 320 in 260..380 "Długość ramienia"\n' if any(isinstance(v,str) for q in p for v in q) else ''
        open(f'{kat}/kabel_{n}.part.txt','w').write(f'''partdown 2
part "Przewód: {co}" {{
  material "PVC cable" (density: 2.2 g/cm3)
  color "{'#2b2f34' if d>4 else '#5a6d80'}"
  bought
  designation "{'Wiązka' if d>6 else 'Przewód'} Ø{d:g}: {co}"
{par}  // rough: tor pokazowy; na maszynie zostawić luz na ruch, spiąć opaskami co 80
  zyla = tube(along: [{', '.join('['+', '.join(t(v) for v in q)+']' for q in p)}], d: {d:g}, bend: {r:g})
  frame o = place(origin: [0, 0, 0], z: [0, 0, 1])
}}
''')
        wstaw(f'k_{n}',f'kabel_{n}',na,('l_: l1' if 'l1' in str(p) else 'l_: l2') if par else '')
