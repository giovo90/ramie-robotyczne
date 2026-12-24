#!/usr/bin/env python3
"""BOM z modelu: bom.py built.json main.asm.txt KATALOG_PROJEKTU KATALOG_WYJŚCIOWY
Liczby części z modelu są liczone z listy brył, łączniki i elektronika z tabel niżej.
Zapisuje bom.csv, bom.xlsx, bom.md, pozycje.json (numery do rysunku) i zakładkę build_it.tab.txt."""
import sys,json,re,csv,math
G='g'
# (poz, nazwa, bryły (wzorce), specyfikacja, źródło, uwagi)
MODEL=[
(1,'Szyna HGR15, 3000 mm',['szyna_g1','szyna_d2'],'HIWIN HGR15 lub zamiennik, podziałka 60, końce szlifowane do łączenia','kupić','oś X, góra i dół'),
(2,'Szyna HGR15, 2000 mm',['szyna_g2','szyna_d1'],'HIWIN HGR15 lub zamiennik, końce szlifowane do łączenia','kupić','złącza przesunięte względem siebie o 1 m'),
(3,'Szyna HGR15, 1000 mm',['szyna_z'],'HIWIN HGR15 lub zamiennik, podziałka 60','kupić','oś Z'),
(4,'Wózek HGH15CA',['wozek_g.','wozek_d.','wozek_z[dg]'],'klasa C, lekkie napięcie wstępne (Z0/ZA)','kupić','4 na X, 2 na Z'),
(5,'Płyta wózków X',['plyta_g','plyta_d'],'aluminium 6061-T6, 276×94×10 z wyciętym narożem, cięcie laserem z DXF, gwinty M4','zlecić','dwie takie same'),
(6,'Siodło kolumny',['siodlo_.'],'PETG, 6 obrysów, 20 %','druk','dwa takie same; dolne ustawia się w fasolkach blachy'),
(7,'Profil 20×40, L = 1060 mm (kolumna)',['profil_k.'],'profil konstrukcyjny 20×40 rowek 6, gwinty M6 w rdzeniach obu czół','ciąć','cały robot z jednego przekroju: razem 4,05 m, zamówić 4,2 m'),
(8,'Głowica górna osi Z',['glowica_zg'],'PETG, 6 obrysów, 20 %','druk',''),
(9,'Głowica dolna osi Z',['glowica_zd'],'PETG, 6 obrysów, 20 %','druk',''),
(10,'Śruba Tr12×3, L = 1100 mm',['sruba_z'],'stal, walcowana, końce bez obróbki','kupić','prostość min. 0,3 mm/m'),
(11,'Nakrętka Tr12×3 z kołnierzem',['nakretka'],'brąz, korpus Ø22, kołnierz Ø38','kupić','zmierzyć przed drukiem oprawy (poz. 25)'),
(12,'Sprzęgło 5/12, Ø22×25',['sprzeglo'],'zaciskowe','kupić',''),
(13,'Płyta silnika X',['plyta_mx'],'aluminium 6061-T6, 5 mm, cięcie laserem z DXF','zlecić','na dolnej płycie wózków, pod śrubami siodła; zastępuje drukowany wspornik'),
(14,'Silnik X: NEMA23 z enkoderem',['silnik_x'],'pętla zamknięta, min. 1,2 Nm, wał Ø8, korpus do 80 mm','kupić','ze sterownikiem STEP/DIR 24–48 V'),
(15,'Koło HTD5M, 20 z, pas 15, otwór 8',['kolo_x'],'aluminium, 2 wkręty dociskowe','kupić','Ø podziałowa 31,83'),
(16,'Rolka gładka Ø22, otwór 5, pas 15',['rolka_x.'],'łożyskowana, z kołnierzami','kupić','opasanie koła X'),
(17,'Pas HTD5M-15 otwarty, z kordem stalowym',['pas_x'],'5,6 m','kupić','pod blatem, stoi na boku w ceowniku poz. 64; w tym 2 odcinki po 50 mm do zacisków'),
(18,'Kotwa pasa i zderzak',['kotwa_.'],'PETG, 6 obrysów, 20 %','druk','lewa i prawa (lustro)'),
(19,'Koryto kabla, 2500 mm',['koryto_.'],'PVC ok. 40×25','kupić','pod blatem, prowadnik kablowy leży w środku'),
(20,'Szafka elektroniki',['szafka'],'ASA, 3 obrysy, 20 %','druk',''),
(21,'Płyta osi Z',['plyta_z'],'aluminium 6061-T6, 162×100×10, cięcie laserem z DXF, gwinty M5','zlecić',''),
(22,'Korpus J1',['korpus_j1'],'PETG, 6 obrysów, 20 %','druk','druk na boku'),
(23,'Łożysko 6806-2RS',['loz_j1.','loz_j2.'],'30×42×7','kupić','J1 i J2'),
(24,'Łożysko 6804-2RS',['loz_j3.'],'20×32×7','kupić','J3'),
(25,'Oprawa nakrętki Z',['oprawa_nakretki'],'PETG, 6 obrysów, 20 %','druk','druk na boku'),
(26,'Łożysko 6001-2RS',['loz_z.'],'12×28×8','kupić','śruba Z'),
(27,'Silnik NEMA17 z MK3',['silnik_z','silnik_j.','silnik_u'],'silniki X, Y, E z dwóch zestawów','MK3','J1, J2, J3, Z, posuw; 1 zostaje na zapas'),
(28,'Przekładnia planetarna 5:1',['przekl_j.'],'StepperOnline EG17-G5, wał 8','kupić','zmierzyć rozstaw śrub i wpisać w rozstaw_srub (poz. 22 i 36)'),
(29,'Koło HTD3M, 20 z, pas 15, otwór 8',['kolo_j[12]m'],'aluminium','kupić','J1, J2'),
(30,'Pas zamknięty HTD3M 339-3M-15',['pas_j1'],'113 z','kupić','C = 80,0 mm'),
(31,'Pas zamknięty HTD3M 435-3M-15',['pas_j2'],'145 z','kupić','C = 130,7 mm'),
(32,'Nasada ramienia',['nasada_.'],'PETG, 6 obrysów, 20 %','druk',''),
(33,'Końcówka ramienia L1 (gniazda 6806)',['koncowka_1'],'PETG, 6 obrysów, 20 %','druk',''),
(34,'Końcówka ramienia L2 (gniazda 6804)',['koncowka_2'],'PETG, 6 obrysów, 20 %','druk',''),
(35,'Profil 20×40, L = 394 mm (ramię)',['profil_[12].'],'ten sam profil, 12 otworów Ø6 na wylot','ciąć','cztery takie same, wiercić według wzorników A4'),
(36,'Płyta silnika J2 i J3',['plyta_m[23]'],'aluminium 6061-T6, 92×74×5, cięcie laserem z DXF','zlecić','dwie takie same; J2: 190 mm od osi J1, J3: 170 mm od osi J2'),
(37,'Blacha kolumny',['blacha_k.'],'aluminium 6061-T6, 1060×74×5, cięcie laserem z DXF, 16 gwintów M4 w jednej sztuce','zlecić','dwie takie same, przód i tył kolumny'),
(38,'Wał J1 Ø30/20, L = 145 mm',['wal_j1'],'rura precyzyjna, Ø30 h7','ciąć','środkiem idą przewody'),
(39,'Wał J2 Ø30/20, L = 112 mm',['wal_j2'],'rura precyzyjna, Ø30 h7','ciąć',''),
(40,'Wał J3 Ø20/12, L = 132 mm',['wal_j3'],'rura precyzyjna Ø20 h7, 2 gwinty M4 w ściance','ciąć',''),
(41,'Koło HTD3M, 90 z, pas 15',['kolo_j[12]'],'PETG, 6 obrysów, 20 %','druk','J1, J2'),
(42,'Pierścień zaciskowy Ø30',['pierscien_j.'],'stal, dwudzielny','kupić','kasuje luz osiowy J1, J2'),
(43,'Koło GT2, 16 z, otwór 5',['kolo_j3m','kolo_um'],'z osi X i Y MK3','MK3','J3, posuw'),
(44,'Pas zamknięty GT2-6, 400 mm',['pas_j3'],'200 z','kupić','C = 150,6 mm'),
(45,'Koło J3 GT2, 80 z, z piastą',['kolo_j3'],'PETG, 6 obrysów, 20 %','druk',''),
(46,'Kołnierz J3 (ISO 9409-1-50-4-M6)',['kolnierz'],'PETG, 6 obrysów, 20 %','druk','przyłącze innych narzędzi'),
(47,'Korpus chwytaka',['korpus'],'PETG, 6 obrysów, 20 %','druk','pochyla się na osi poz. 71'),
(48,'Profil 20×40, L = 352 mm (belka)',['belka'],'ten sam profil, 2 gwinty M6 w jednym czole','ciąć','bez wiercenia, szyna MGN12 na nakrętkach w rowku'),
(49,'Szyna MGN12, 300 mm',['szyna_u'],'podziałka 25','kupić','posuw'),
(50,'Wózek MGN12H',['wozek_u'],'rozstaw śrub 20×20','kupić',''),
(51,'Ząb tacy z hakiem',['taca_.'],'aluminium 6061-T6, 348×36×5, cięcie laserem z DXF, 2 gwinty M4','zlecić','dwa takie same; hak na końcu otwiera drzwi X1 i H2D'),
(52,'Szczęka dolna',['szczeka_d'],'PETG, 6 obrysów, 20 %','druk','dwie dolne powierzchnie chwytne, uchwyt serwa i pasa'),
(53,'Szczęka górna',['szczeka_g'],'aluminium 6061-T6, 5 mm, cięcie laserem z DXF','zlecić','dwie górne powierzchnie chwytne'),
(54,'Napinacz posuwu',['napinacz'],'PETG, 6 obrysów, 20 %','druk',''),
(55,'Rolka GT2 na łożysku',['rolka_u'],'2 × 623-2RS z podkładkami','kupić',''),
(56,'Pas GT2-6 otwarty',['pas_u'],'0,85 m, z osi X MK3','MK3','posuw'),
(57,'Czujnik PINDA',['pinda'],'z MK3','MK3','wykrywa zaczep płyty w szczękach'),
(58,'Płyta robocza PEI',['arkusz_.*'],'MK4 254×241, X1 257×257, H2D 350×320','jest / dokupić','po 1 w drukarce, do 7 czystych MK4/X1 i do 4 H2D w regałach'),
(59,'Zaczep płyty',['zaczep_.*'],'stal sprężynowa 1.4310, 1 mm, 33×160, cięcie laserem z DXF','zlecić','po 1 na płytę, klejony na przedniej krawędzi'),
(60,'Podstawa pod H2D',['podstawa'],'sklejka 18 mm, wysokość 88 mm','zlecić','podnosi drzwi H2D nad siodło kolumny'),
(61,'Bok regału, rowki ze spadkiem 15°',['regal_[lp]','regal_h_[lp]'],'sklejka 15 mm, frezowanie','zlecić','para na 7 płyt MK4/X1 i para na 4 płyty H2D'),
(62,'Łącznik regału',['regal_[dg]','regal_h_[dg]'],'sklejka 15 mm','ciąć','po 2 na regał, dwie długości'),
(63,'Półka na wydruk',['polka_.'],'sklejka 12 mm, listwa oporowa z tyłu','ciąć','trzy na płyty MK4/X1, jedna na H2D'),
(64,'Ceownik pasa X, 2500 mm',['listwa_.'],'PVC lub aluminium 20×10×1,5','kupić','pod przednią krawędzią blatu, niesie pas'),
(65,'Guma chwytna 19×24×2',['guma_[dg].'],'NBR lub silikon ok. 60 ShA','kupić','2 na dolnej i 2 na górnej szczęce, klej do gumy'),
(66,'Serwo standard, min. 25 kg·cm przy 6 V',['serwo'],'metalowe zębatki, orczyk 9 mm od osi','kupić','otwiera szczęki; zamykają sprężyny'),
(67,'Sprężyna naciskowa 1,4×10×25',['sprezyna_.'],'6 zwojów czynnych, ok. 10 N/mm','kupić','trzyma płytę bez zasilania'),
(68,'Oś szczęki Ø5, L = 134 mm',['os_szczek'],'stal nierdzewna, 2 pierścienie osadcze','ciąć',''),
(69,'Cięgno M3 z przegubem kulowym',['ciegno'],'regulowane, ok. 40 mm','kupić','serwo do szczęki górnej'),
(70,'Widły pochylenia',['widelki'],'PETG, 6 obrysów, 20 %','druk','między kołnierzem J3 a korpusem chwytaka'),
(71,'Oś pochylenia Ø10, L = 118 mm',['os_poch'],'stal, h8, 2 pierścienie osadcze zewnętrzne','ciąć','z 2 tulejkami ślizgowymi z kołnierzem 10/12'),
(72,'Policzek z krzywką',['policzek_l'],'aluminium 6061-T6, 5 mm, cięcie laserem z DXF','zlecić','krawędź krzywki bez gratu'),
(73,'Policzek bez krzywki',['policzek_p'],'aluminium 6061-T6, 5 mm, cięcie laserem z DXF','zlecić','oparcie 15° po drugiej stronie'),
(74,'Nośnik szczęk',['nosnik'],'aluminium 6061-T6, 5 mm, cięcie laserem z DXF','zlecić','między wózkiem MGN12 a szczęką dolną'),
(75,'Wspornik rolki krzywki',['wsp_rolki'],'PETG, 6 obrysów, 20 %','druk',''),
(76,'Łożysko 625-2RS',['rolka_k'],'5×16×5','kupić','rolka krzywki'),
(77,'Oprawka osi szczęki',['oprawka_.'],'PETG, 6 obrysów, 20 %','druk',''),
(78,'Ucho na drzwi',['ucho_.*'],'PETG, 6 obrysów, 20 %','druk','klejone do szyby X1 i H2D taśmą VHB'),
]
POZA={'blat':'blat, istnieje','noga_..':'nogi stołu, istnieją','mk4_.|x1|h2d|drzwi_.*':'drukarki, istnieją','wydruk_.*':'przykładowy wydruk'}
SZT={58:15,59:15}     # 4 w drukarkach i 11 w regałach, w modelu pokazano część
# (poz, nazwa, sztuk, gdzie, źródło)
LACZ=[
(101,'Śruba M4×20 ISO 4762',166,'szyny X do blatu: po 50 + 33 otwory na stronę'),
(102,'Wkładka gwintowana do drewna M4×10 (typ E)',166,'szyny X, wpuszczone od góry i od spodu; razem 20 mm w blacie 32 mm'),
(103,'Śruba M4×16 ISO 4762',16,'szyna Z do przedniej blachy kolumny'),
(104,'Śruba M4×14 ISO 4762',24,'płyty X i płyta Z do wózków'),
(105,'Śruba M5×10 ISO 7380 + podkładka + nakrętka rowkowa M5 (rowek 6)',48,'blachy kolumny do profili, 4 Nm'),
(106,'Śruba M6×120 ISO 4762 + nakrętka samohamowna + 2 podkładki',12,'siodła do płyt X na wylot, na dole także przez płytę silnika X'),
(107,'Śruba M5×50 ISO 4762 + podkładka + nakrętka rowkowa M5 (rowek 6)',8,'siodła do boku kolumny, przez tylną blachę'),
(108,'Śruba M5×25 ISO 4762 + podkładka + nakrętka rowkowa M5 (rowek 6)',8,'siodła do tyłu kolumny'),
(109,'Śruba M6×35 ISO 4762 + podkładka',8,'głowice Z do czół profili, 8 Nm'),
(111,'Śruba M5×20 ISO 4762 + nakrętka samohamowna',4,'silnik X do płyty silnika'),
(112,'Śruba M5×40 ISO 4762 + 2 nakrętki',2,'osie rolek X'),
(113,'Śruba M5×20 ISO 4762',5,'korpus J1 do płyty Z'),
(114,'Śruba M5×30 ISO 4762',2,'oprawa nakrętki do płyty Z'),
(115,'Śruba M3×16 ISO 4762 + wkładka mosiężna M3',2,'kołnierz nakrętki Tr12'),
(116,'Śruba M5×100 ISO 4762 + nakrętka samohamowna + 2 podkładki Ø15',24,'nasady i końcówki, przez oba profile'),
(117,'Śruba M4×30 ISO 4762 + wkładka mosiężna M4×8',8,'koła J1 i J2 do nasad'),
(118,'Śruba M4×10 ISO 4762 + podkładka + nakrętka rowkowa M4 (rowek 6)',8,'płyty silników J2, J3 w górnych rowkach profili'),
(119,'Śruba M3×14 ISO 4762 + podkładka',4,'przekładnia J1'),
(120,'Śruba M3×10 ISO 4762',12,'przekładnia J2, silnik J3, silnik posuwu'),
(121,'Śruba M3×14 ISO 4762 (klucz min. 60 mm)',4,'silnik Z, od dołu głowicy'),
(122,'Śruba M4×16 ISO 4762',2,'koło J3 do wału'),
(123,'Śruba M4×25 ISO 4762 + nakrętka samohamowna',1,'zacisk kołnierza J3'),
(124,'Śruba M6×25 ISO 4762 + wkładka mosiężna M6×10',4,'widły do kołnierza J3'),
(125,'Śruba M4×8 ISO 4762 + podkładka + nakrętka rowkowa M4 (rowek 6)',4,'belka w korpusie, od spodu'),
(126,'Śruba M4×16 ISO 4762 + podkładka',4,'zęby tacy, z boku w gwint w blasze'),
(127,'Śruba M3×8 ISO 4762 + nakrętka rowkowa M3 (rowek 6)',12,'szyna MGN12 do rowka belki'),
(128,'Śruba M3×14 ISO 4762 + podkładka',4,'szczęka dolna i nośnik do wózka MGN12'),
(129,'Śruba M3×20 ISO 4762 + 2 nakrętki',1,'oś rolki posuwu'),
(131,'Klej epoksydowy odporny na 120 °C',1,'zaczep do płyty, pas 11 mm odtłuszczony i zmatowiony'),
(132,'Pręt gwintowany M8×100 + 2 nakrętki + podkładki Ø24',2,'kotwy pasa, na wylot przez blat'),
(133,'Śruba M5×20 + wkładka do drewna M5×12 + podkładka',4,'stopy kotew'),
(134,'Śruba M5×20 + wkładka mosiężna M5×8',6,'docisk pasa, 3 na kotwę'),
(135,'Płaskownik stalowy 15×2×60',2,'docisk pasa'),
(136,'Odbój gumowy M6, Ø20',2,'zderzaki końców X'),
(137,'Pierścień zaciskowy Ø12',2,'śruba Z nad i pod łożyskiem dolnym'),
(138,'Śruba M5×16 + podkładka + nakrętka rowkowa M5 (rowek 6)',4,'szafka do kolumny, przez tylną blachę')
 ,(142,'Śruba M6×16 ISO 4762',2,'napinacz do czoła belki'),
(139,'Wkręt do drewna 3,5×16',20,'koryta kabla'),
(140,'Wkręt do drewna 4×35',24,'regał i półki'),
(143,'Śruba M5×16 ISO 4762 + wkładka mosiężna M5×8',6,'policzki do wideł'),
(144,'Śruba M3×16 ISO 4762 + nakrętka',8,'nośnik do szczęki dolnej, oprawki osi do szczęki górnej'),
(145,'Śruba M3×10 ISO 4762 + nakrętka',2,'gniazda sprężyn na szczęce górnej, łeb w środku sprężyny'),
(146,'Śruba M4×12 ISO 4762 + wkładka mosiężna M4×8',2,'wspornik rolki do nośnika'),
(147,'Śruba M5×25 ISO 4762 + nakrętka samohamowna + podkładka 1 mm',1,'oś rolki krzywki 625'),
(148,'Tulejka ślizgowa z kołnierzem 10/12×10',2,'oś pochylenia w korpusie'),
(149,'Pierścień osadczy zewnętrzny Ø10 (DIN 471) i Ø5 (DIN 6799)',4,'po 2 na oś pochylenia i oś szczęki'),
(150,'Śruba M4×16 ISO 4762 + nakrętka',4,'serwo do szczęki dolnej'),
(151,'Taśma VHB 3M, 1 mm',1,'ucha na drzwi, 2 × 50×40 mm'),
(152,'Wkręt do drewna 3,5×16',20,'ceownik pasa do blatu'),
(141,'Kątownik stalowy 100×100 z kołkami i śrubami',4,'stół do ściany lub podłogi, żeby się nie przechylił'),
]
ELEK=[
(201,'ESP32-S3-DevKitC-1',1,'sterowanie','kupić'),
(202,'Sterownik TMC2209 z radiatorem',6,'J1, J2, J3, Z, posuw + 1 zapas; Einsy ma tylko 4 kanały','kupić'),
(203,'Sterownik silnika X (pętla zamknięta, 24–48 V)',1,'zwykle w zestawie z poz. 14','kupić'),
(204,'Płytka nośna sterowników',1,'uniwersalna, listwy goldpin, kondensatory 100 µF/50 V na każdy sterownik','kupić'),
(205,'Zasilacz 24 V, 350 W',1,'np. MeanWell LRS-350-24, pod blatem w środku długości','kupić'),
(206,'Przetwornica 24 V na 5 V, 3 A',1,'','kupić'),
(216,'Przetwornica 24 V na 6 V, 5 A',1,'serwo szczęk','kupić'),
(207,'Konwerter poziomów 3,3/5 V, 4 kanały',1,'PINDA i wejścia sterownika X','kupić'),
(208,'Wyłącznik krańcowy',7,'X (2 końce), Z (2 końce), J1, J2, J3','kupić'),
(209,'Przycisk bezpieczeństwa NC z ryglem',2,'oba końce stołu','kupić'),
(210,'Stycznik lub przekaźnik 24 V, 20 A',1,'odcina zasilanie napędów','kupić'),
(211,'Bezpieczniki 10 A i 5 A z gniazdami',2,'','kupić'),
(212,'Prowadnik kablowy, wnętrze ok. 15×20 mm',1,'2,8 m, zasilanie od środka szyny','kupić'),
(213,'Przewód silikonowy lub elastyczny 4×0,5 mm²',1,'15 m','kupić'),
(215,'Obudowa zasilacza z dławikami',1,'zakryte zaciski 230 V, przewód z uziemieniem','kupić'),
(214,'Przewód zasilający elastyczny 3×1,5 mm²',1,'6 m','kupić'),
]
def zbierz(built,asm):
    d=json.load(open(built)); b=[x['id'].split('#')[1] for x in d['bodies']]; f={x['id'].split('#')[1]:x for x in d['bodies']}
    zost=set(b); wyn=[]
    for poz,n,wz,sp,zr,uw in MODEL:
        ile=[x for x in b if any(re.fullmatch(w,x) for w in wz)]
        if poz in(58,59): ile=[x for x in ile if x in zost]
        assert ile,(poz,n); assert set(ile)<=zost,(poz,n,set(ile)-zost); zost-=set(ile)
        wyn.append(dict(poz=poz,nazwa=n,szt=SZT.get(poz,len(ile)),spec=sp,zrodlo=zr,uwagi=uw,bryly=ile,plik=sorted({f[x]['file'] for x in ile}),masa=round(f[ile[0]]['grams'],1)))
    zost={x for x in zost if not any(re.fullmatch(w,x) for w in POZA)}
    assert not zost,('bryły bez pozycji',zost)
    return wyn
def main(built,asm,proj,out):
    m=zbierz(built,asm); wiersze=[(x['poz'],x['nazwa'],x['szt'],x['spec'],x['zrodlo'],x['uwagi'],x['masa'],', '.join(x['plik'])) for x in m]
    wiersze+=[(p,n,s,'',('kupić'),g,'','') for p,n,s,g in LACZ]+[(p,n,s,'',z,g,'','') for p,n,s,g,z in ELEK]
    nag=('Poz.','Nazwa','Sztuk','Specyfikacja','Źródło','Uwagi / gdzie','Masa 1 szt. [g]','Plik modelu')
    with open(out+'/bom.csv','w',newline='',encoding='utf-8-sig') as f: w=csv.writer(f,delimiter=';'); w.writerow(nag); w.writerows(wiersze)
    from openpyxl import Workbook
    from openpyxl.styles import Font,PatternFill,Alignment
    from openpyxl.utils import get_column_letter
    wb=Workbook(); ws=wb.active; ws.title='BOM'; ws.append(nag+('Cena 1 szt. [zł]','Razem [zł]'))
    for r in wiersze: ws.append(r+(None,f'=IF(I{ws.max_row+1}="","",C{ws.max_row+1}*I{ws.max_row+1})'))
    n=ws.max_row; ws.append((None,'Suma')+(None,)*7+(f'=SUM(J2:J{n})',))
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='3A4148'); c.alignment=Alignment(wrap_text=True,vertical='center')
    kol={'druk':'DDF1EC','MK3':'FBE6D3','zlecić':'E5E8F5','ciąć':'EFEFEF'}
    for r in ws.iter_rows(min_row=2,max_row=n):
        if r[4].value in kol: r[4].fill=PatternFill('solid',fgColor=kol[r[4].value])
        for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
        for c in r[8:10]: c.number_format='#,##0.00'
    for i,w in enumerate((7,44,8,46,13,50,12,26,12,12),1): ws.column_dimensions[get_column_letter(i)].width=w
    ws.freeze_panes='C2'; ws.auto_filter.ref=f'A1:J{n}'; ws.page_setup.orientation='landscape'; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.print_title_rows='1:1'
    wb.save(out+'/bom.xlsx')
    with open(out+'/bom.md','w') as f:
        f.write('# BOM\n\nGenerowany przez `tools/bom.py` z modelu. Wersja z polem na ceny: [bom.xlsx](bom.xlsx).\n')
        for t,a,b in (('Części z modelu',1,99),('Łączniki i drobnica',100,199),('Elektronika',200,299)):
            f.write(f'\n## {t}\n\n| Poz. | Nazwa | Szt. | Specyfikacja | Źródło | Uwagi / gdzie |\n|---|---|---|---|---|---|\n')
            for r in wiersze:
                if a<=r[0]<=b: f.write('| '+' | '.join(str(v) for v in r[:6])+' |\n')
    json.dump({b:x['poz'] for x in m for b in x['bryly']},open(out+'/pozycje.json','w'),ensure_ascii=False,indent=0)
    dr=[x for x in m if x['zrodlo']=='druk']; print('pozycji',len(wiersze),'| drukowanych sztuk',sum(x['szt'] for x in dr),'| masa druku',round(sum(x['szt']*x['masa'] for x in dr)/1000,2),'kg')
if __name__=='__main__': main(*sys.argv[1:5])
