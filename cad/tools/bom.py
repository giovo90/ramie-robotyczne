#!/usr/bin/env python3
"""BOM z modelu: bom.py built.json main.asm.txt KATALOG_PROJEKTU KATALOG_WYJŚCIOWY
Liczby części z modelu są liczone z listy brył, łączniki i elektronika z tabel niżej.
Zapisuje bom.csv, bom.xlsx, bom.md, pozycje.json (numery do rysunku) i zakładkę build_it.tab.txt."""
import sys,json,re,csv,math
G='g'
# (poz, nazwa, bryły (wzorce), specyfikacja, źródło, uwagi)
L5='EN AW-6082-T6, 5 mm, laser z DXF'; D='PETG, 6 obrysów, 20 %'
MODEL=[
(1,'Szyna HGR15, 3000 mm',['szyna_g1','szyna_d2'],'HIWIN HGR15 lub zamiennik, podziałka 60, końce szlifowane do łączenia','kupić','oś X, góra i dół'),
(2,'Szyna HGR15, 2000 mm',['szyna_g2','szyna_d1'],'HIWIN HGR15 lub zamiennik, końce szlifowane do łączenia','kupić','złącza przesunięte względem siebie o 1 m'),
(3,'Szyna HGR15, 1000 mm',['szyna_z'],'HIWIN HGR15 lub zamiennik, podziałka 60','kupić','oś Z'),
(4,'Wózek HGH15CA',['wozek_g.','wozek_d.','wozek_z[dg]'],'klasa C, lekkie napięcie wstępne (Z0/ZA)','kupić','4 na X, 2 na Z'),
(5,'Płyta wózków X',['plyta_g','plyta_g2','plyta_d','plyta_d2'],L5+', 276×94, gwinty M4','zlecić','po dwie jedna na drugiej, u góry i u dołu'),
(6,'Siodło kolumny górne',['siodlo_g'],D,'druk','tył obniżony o 56 pod wysunięty stół MK4'),
(7,'Siodło kolumny dolne',['siodlo_d'],D,'druk','ustawia się w fasolkach blachy, pionuje kolumnę'),
(8,'Profil 20×40, L = 1060 mm (kolumna)',['profil_k.'],'profil konstrukcyjny 20×40 rowek 6, gwinty M6 w rdzeniach obu czół','ciąć','cały robot z jednego przekroju: razem 4,05 m, zamówić 4,2 m'),
(9,'Blacha kolumny',['blacha_k.'],L5+', 1060×74, 16 gwintów M4 w jednej sztuce','zlecić','dwie takie same, przód i tył'),
(10,'Głowica górna osi Z',['glowica_zg'],D,'druk',''),
(11,'Głowica dolna osi Z',['glowica_zd'],D,'druk',''),
(12,'Śruba Tr12×3, L = 1100 mm',['sruba_z'],'stal, walcowana, końce bez obróbki','kupić','prostość min. 0,3 mm/m'),
(13,'Nakrętka Tr12×3 z kołnierzem',['nakretka'],'brąz, korpus Ø22, kołnierz Ø38','kupić','zmierzyć przed drukiem oprawy (poz. 24)'),
(14,'Sprzęgło 5/12, Ø22×25',['sprzeglo'],'zaciskowe','kupić',''),
(15,'Płyta silnika X',['plyta_mx'],L5+', gwinty M5, 4 pogłębienia','zlecić','na dolnym siodle'),
(16,'Silnik X: NEMA23 z enkoderem',['silnik_x'],'pętla zamknięta, min. 1,2 Nm, wał Ø8, korpus do 80 mm','kupić','ze sterownikiem STEP/DIR 24–48 V'),
(17,'Koło HTD5M, 20 z, pas 15, otwór 8',['kolo_x'],'aluminium, 2 wkręty dociskowe','kupić','Ø podziałowa 31,83'),
(18,'Rolka gładka Ø22, otwór 5, pas 15',['rolka_x.'],'łożyskowana, z kołnierzami','kupić','opasanie koła X'),
(19,'Pas HTD5M-15 otwarty, z kordem stalowym',['pas_x'],'5,6 m','kupić','pod blatem, stoi na boku w ceowniku poz. 20; w tym 2 odcinki po 50 mm do zacisków'),
(20,'Ceownik pasa X, 2500 mm',['listwa_.'],'PVC lub aluminium 20×10×1,5','kupić','pod przednią krawędzią blatu, niesie pas'),
(21,'Kotwa pasa i zderzak',['kotwa_.'],D,'druk','lewa i prawa (lustro)'),
(22,'Szafka elektroniki',['szafka'],'ASA, 3 obrysy, 20 %','druk',''),
(23,'Płyta osi Z',['plyta_z','plyta_z2'],L5+', 162×115, gwinty M6 i M5','zlecić','dwie jedna na drugiej, gwintować razem'),
(24,'Oprawa nakrętki Z',['oprawa_nakretki'],D,'druk','druk na boku'),
(25,'Łożysko 6001-2RS',['loz_z.'],'12×28×8','kupić','śruba Z'),
(26,'Korpus J1, połówka tylna',['korpus_j1'],D,'druk','gniazda łożysk otwarte do góry, bez podpór'),
(27,'Korpus J1, połówka przednia',['pokrywa_j1'],D,'druk','sześć śrub M6×120 ściska połówki na łożyskach'),
(28,'Łożysko 6806-2RS',['loz_j1.','loz_j2.'],'30×42×7','kupić','J1 i J2'),
(29,'Łożysko 6804-2RS',['loz_j3.'],'20×32×7','kupić','J3'),
(30,'Wał J1, L = 168 mm',['wal_j1'],'rura Ø32/20 podtoczona na Ø30 h7 na obu końcach, środek Ø32 na długości 83','toczyć','grubszy środek opiera się o bieżnie wewnętrzne'),
(31,'Wał J2, L = 113 mm',['wal_j2'],'rura Ø32/20 podtoczona na Ø30 h7, środek Ø32 na długości 28','toczyć','jak J1'),
(32,'Wał J3, L = 133 mm',['wal_j3'],'rura Ø22/14 podtoczona na Ø20 h7, środek Ø22 na długości 28','toczyć','środkiem idą przewody chwytaka'),
(33,'Dystans łożysko–koło Ø30/35×5',['dystans_j[12]'],'aluminium, toczony','toczyć','między bieżnią wewnętrzną a kołem; luz osiowy kasują podkładki DIN 988'),
(34,'Dystans łożysko–koło Ø20/25×5',['dystans_j3'],'aluminium, toczony','toczyć','J3'),
(35,'Nasada ramienia (górna część węzła)',['nasada_.'],D,'druk','zaciska wał, koło przykręcane od spodu'),
(36,'Końcówka L1, połówka (gniazda 6806)',['koncowka_1[lp]'],D,'druk','dolna część węzła J2, lewa i prawa (lustro)'),
(37,'Końcówka L2, połówka (gniazda 6804)',['koncowka_2[lp]'],D,'druk','dolna część węzła J3, lewa i prawa (lustro)'),
(38,'Profil 20×40, L = 394 mm (ramię)',['profil_[12].'],'ten sam profil, 12 otworów Ø6 na wylot','ciąć','cztery takie same, wiercić według wzorników A4'),
(39,'Koło HTD3M, 90 z, pas 15, z krzywką krańcówki',['kolo_j[12]'],D,'druk','J1, J2; przykręcane 4 × M4 do nasady'),
(40,'Koło J3 GT2, 80 z, z krzywką krańcówki',['kolo_j3'],D,'druk','przykręcane 4 × M4 do piasty'),
(41,'Piasta koła J3',['piasta_j3'],D,'druk','zacisk na wale J3'),
(42,'Kołnierz J3 (ISO 9409-1-50-4-M6)',['kolnierz'],D,'druk','przyłącze innych narzędzi'),
(43,'Płyta silnika J1',['plyta_m1'],L5+', 100×70','zlecić','fasolki ±4 napinają pas'),
(44,'Płyta silnika J2 i J3',['plyta_m[23]'],L5+', 92×74','zlecić','dwie takie same, przesuw w rowkach profili napina pas'),
(45,'Silnik NEMA17 z MK3',['silnik_z','silnik_j.','silnik_u'],'silniki X, Y, E z dwóch zestawów','MK3','J1, J2, J3, Z, posuw; 1 zostaje na zapas'),
(46,'Przekładnia planetarna 5:1',['przekl_.*'],'StepperOnline EG17-G5, wał 8','kupić','J1, J2, posuw; zmierzyć rozstaw śrub i wpisać w rozstaw_srub'),
(47,'Koło HTD3M, 20 z, pas 15, otwór 8',['kolo_j[12]m'],'aluminium','kupić','J1, J2'),
(48,'Pas zamknięty HTD3M 339-3M-15',['pas_j1'],'113 z','kupić','C = 80,0 mm'),
(49,'Pas zamknięty HTD3M 435-3M-15',['pas_j2'],'145 z','kupić','C = 130,7 mm'),
(50,'Koło GT2, 16 z, otwór 5',['kolo_j3m'],'z osi X lub Y MK3','MK3','J3'),
(51,'Pas zamknięty GT2-6, 400 mm',['pas_j3'],'200 z','kupić','C = 150,6 mm'),
(52,'Widły pochylenia',['widelki'],D,'druk','między kołnierzem J3 a korpusem chwytaka'),
(53,'Policzek ze zderzakiem prostowania',['policzek_l'],L5,'zlecić','niesie klocek śruby prostowania'),
(54,'Policzek prosty',['policzek_p'],L5,'zlecić',''),
(55,'Klocek śruby prostowania',['klocek'],D,'druk',''),
(56,'Oś pochylenia Ø10, L = 118 mm',['os_poch'],'stal, h8, 2 pierścienie osadcze zewnętrzne','ciąć','z 2 tulejkami ślizgowymi z kołnierzem 10/12'),
(57,'Korpus chwytaka',['korpus'],D,'druk','pochyla się na osi poz. 56'),
(58,'Profil 20×40, L = 352 mm (belka)',['belka'],'ten sam profil, 2 gwinty M6 w jednym czole','ciąć','bez wiercenia, szyna MGN12 na nakrętkach w rowku'),
(59,'Szyna MGN12, 300 mm',['szyna_u'],'podziałka 25','kupić','posuw'),
(60,'Wózek MGN12H',['wozek_u'],'rozstaw śrub 20×20','kupić',''),
(61,'Ząb tacy z hakiem',['taca_.'],L5+', 348×36, 2 gwinty M4','zlecić','dwa takie same; hak na końcu otwiera drzwi X1 i H2D'),
(62,'Nośnik szczęk',['nosnik'],L5+', gwinty M3, pogłębienia','zlecić','między wózkiem MGN12 a szczęką dolną'),
(63,'Szczęka dolna',['szczeka_d'],D,'druk','dwie dolne powierzchnie chwytne, zacisk pasa i serwo'),
(64,'Szczęka górna',['szczeka_g'],L5,'zlecić','dwie górne powierzchnie chwytne'),
(65,'Popychacz prostowania',['popychacz'],D,'druk','na nośniku szczęk, ostatnie 16 mm posuwu prostuje tacę'),
(66,'Oprawka osi szczęki',['oprawka_.'],D,'druk',''),
(67,'Napinacz posuwu',['napinacz'],D,'druk',''),
(68,'Koło GT2, 20 z, pas 9, otwór 8',['kolo_um'],'aluminium','kupić','posuw, na wale przekładni'),
(69,'Rolka GT2 na łożysku, 20 z, pas 9, otwór 5',['rolka_u'],'','kupić','posuw'),
(70,'Pas GT2-9 otwarty',['pas_u'],'0,85 m, kord szklany lub stalowy','kupić','posuw'),
(71,'Czujnik PINDA',['pinda','pinda_x'],'z MK3','MK3','jeden wykrywa zaczep płyty w szczękach, drugi pozycję kolumny na X'),
(72,'Guma chwytna 19×24×2',['guma_[dg].'],'NBR lub silikon ok. 60 ShA','kupić','2 na dolnej i 2 na górnej szczęce, klej do gumy'),
(73,'Serwo standard, min. 25 kg·cm przy 6 V',['serwo'],'metalowe zębatki, orczyk 9 mm od osi','kupić','otwiera szczęki; zamykają sprężyny'),
(74,'Sprężyna naciskowa 1,4×10×25',['sprezyna_.'],'6 zwojów czynnych, ok. 10 N/mm','kupić','trzyma płytę bez zasilania'),
(75,'Oś szczęki Ø5, L = 134 mm',['os_szczek'],'stal nierdzewna, 2 pierścienie osadcze','ciąć',''),
(76,'Cięgno M3 z przegubem kulowym',['ciegno'],'regulowane, ok. 40 mm','kupić','serwo do szczęki górnej'),
(77,'Mikroprzełącznik KW12-3 z rolką',['kranc_.*'],'5 A, styki NO/NC, rozstaw otworów 9,5 mm','kupić','J1, J2, J3, taca 0° i 15°, końce Z'),
(78,'Uchwyt krańcówki 35 mm',['uchwyt_s.','uchwyt_z[gd]'],D,'druk','jeden plik na 5 miejsc'),
(79,'Uchwyt krańcówki tacy 0°',['uchwyt_t0'],D,'druk','ten sam plik, inne parametry'),
(80,'Uchwyt krańcówki tacy 15°',['uchwyt_t15'],D,'druk','ten sam plik, inne parametry'),
(81,'Uchwyt prowadnika X i czujnika PINDA',['uchwyt_x'],D,'druk',''),
(82,'Flaga pozycji X',['flaga_.*'],D,'druk','pod blatem przy każdej stacji i jedna bazowa'),
(83,'Prowadnik kablowy X, wnętrze 15×30, R38',['prow_x'],'2,4 m','kupić','leży w korycie pod blatem'),
(84,'Prowadnik kablowy Z, wnętrze 15×30, R38',['prow_z'],'0,55 m','kupić','ten sam typ co na X, razem 3 m'),
(85,'Prowadnik kablowy posuwu, wnętrze 10×10, R18',['prow_u'],'0,25 m','kupić',''),
(86,'Koryto prowadnika X, 60×40',['koryto_.'],'PVC, 2390 i 2610 mm, bez pokrywy','kupić','z dwóch odcinków, wisi na poz. 87'),
(87,'Wieszak koryta',['wieszak_.*'],D,'druk','5 krótkich i 5 długich'),
(88,'Uchwyt stały prowadnika Z',['uchwyt_pz'],D,'druk','na kolumnie'),
(89,'Ramię prowadnika Z',['ramie_pz'],D,'druk','na oprawie nakrętki, ma listwę krańcówek Z'),
(90,'Uchwyt stały prowadnika posuwu',['uchwyt_us'],D,'druk','na belce'),
(91,'Uchwyt ruchomy prowadnika posuwu',['uchwyt_ur'],D,'druk','na szczęce dolnej'),
(92,'Płyta robocza PEI',['arkusz_.*'],'MK4 254×241, X1 257×257, H2D 350×320','jest / dokupić','po 1 w drukarce, do 7 czystych MK4/X1 i do 4 H2D w regałach'),
(93,'Zaczep płyty',['zaczep_.*'],'stal sprężynowa 1.4310, 1 mm, 33×160, laser z DXF','zlecić','po 1 na płytę, klejony na przedniej krawędzi; jedyna część z innej blachy'),
(94,'Ucho na drzwi',['ucho_.*'],D,'druk','klejone do szyby X1 i H2D taśmą VHB'),
(95,'Bok regału, rowki ze spadkiem 15°',['regal_[lp]','regal_h_[lp]'],D,'druk','para na 7 płyt MK4/X1 i para na 4 płyty H2D'),
(96,'Łącznik regału',['regal_[dg]','regal_h_[dg]'],D,'druk','po 2 na regał, dwie długości'),
(97,'Półka odkładcza, połówka',['polka_[1-3][lp]'],D,'druk','trzy półki na płyty MK4/X1'),
(98,'Półka odkładcza H2D, połówka',['polka_4[lp]'],D,'druk','jedna półka na płyty H2D'),
(99,'Ogranicznik półki',['ogranicznik_.'],D,'druk','fasolki ±4'),
]
POZA={'mk4_.|x1|h2d|drzwi_.*':'drukarki, istnieją','wydruk_.*':'przykładowy wydruk','zl_.*':'łączniki, tabela zlaczne.py','k_.*':'przewody, tabela kable.py'}
SZT={92:15,93:15}     # 4 w drukarkach i 11 w regałach, w modelu pokazano część
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import zlaczne,kable
# (poz, nazwa, sztuk, gdzie): śruby liczą się z modelu, niżej drobnica, której w modelu nie ma
LACZ=[(101+i,('' if o.startswith('Wkręt') else 'Śruba ')+o+(' + '+d if d else ''),n,g) for i,(o,n,g,d) in enumerate(zlaczne.spis())]
_n=101+len(LACZ)
LACZ+=[(_n+i,*x) for i,x in enumerate([
('Pierścień zaciskowy Ø12',2,'śruba Z nad i pod łożyskiem dolnym'),
('Podkładki pasowane DIN 988 30×42 i 20×28, zestaw 0,1–0,5',1,'luz osiowy J1, J2, J3 pod dystansem'),
('Tulejka ślizgowa z kołnierzem 10/12×10',2,'oś pochylenia w korpusie'),
('Pierścień osadczy zewnętrzny Ø10 (DIN 471) i Ø5 (DIN 6799)',4,'po 2 na oś pochylenia i oś szczęki'),
('Płaskownik stalowy 15×2×60',2,'docisk pasa X'),
('Odbój gumowy M6, Ø20',2,'zderzaki końców X'),
('Klej epoksydowy odporny na 120 °C',1,'zaczep do płyty, pas 11 mm odtłuszczony i zmatowiony'),
('Taśma VHB 3M, 1 mm',1,'ucha na drzwi, 2 × 50×40 mm'),
('Wkręt do drewna 3,5×16',20,'ceownik pasa do blatu'),
('Opaska kablowa 2,5×100',60,'przewody co ok. 80 mm'),
('Kątownik stalowy 100×100 z kołkami i śrubami',4,'stół do ściany lub podłogi, żeby się nie przechylił')])]
_dl=lambda f:math.ceil(sum(kable.dlugosc(k[5]) for k in kable.K if f(k))/1000*1.2*2)/2      # m, z zapasem 20 %
ELEK=[
(201,'ESP32-S3-DevKitC-1',1,'sterowanie','kupić'),
(202,'Sterownik TMC2209 z radiatorem',6,'J1, J2, J3, Z, posuw + 1 zapas; prąd posuwu ograniczyć do 60 %','kupić'),
(203,'Sterownik silnika X (pętla zamknięta, 24–48 V)',1,'zwykle w zestawie z poz. 16','kupić'),
(204,'Płytka nośna sterowników',1,'uniwersalna, listwy goldpin, kondensatory 100 µF/50 V na każdy sterownik','kupić'),
(205,'Zasilacz 24 V, 350 W',1,'np. MeanWell LRS-350-24, pod blatem w środku długości','kupić'),
(206,'Przetwornica 24 V na 5 V, 3 A',1,'','kupić'),
(207,'Przetwornica 24 V na 6 V, 5 A',1,'serwo szczęk','kupić'),
(208,'Konwerter poziomów 3,3/5 V, 4 kanały',2,'dwie PINDY i wejścia sterownika X','kupić'),
(209,'Ekspander wejść MCP23017',1,'7 krańcówek; ESP32 ma za mało wolnych wejść','kupić'),
(210,'Przycisk bezpieczeństwa NC z ryglem',2,'oba końce stołu','kupić'),
(211,'Stycznik lub przekaźnik 24 V, 20 A',1,'odcina zasilanie napędów','kupić'),
(212,'Bezpieczniki 10 A i 5 A z gniazdami',2,'','kupić'),
(213,'Przewód silikonowy lub do prowadników 4×0,34 mm²',1,f'silniki, ok. {_dl(lambda k:"silnik" in k[0] or k[0] in ("glowna_j1","l1","l2","szafka_z"))*3:g} m (w wiązkach kilka żył obok siebie)','kupić'),
(214,'Przewód czujnikowy 3×0,14 mm²',1,f'krańcówki, PINDA, serwo, ok. {_dl(lambda k:"kranc" in k[0] or "pinda" in k[0] or k[0] in ("serwo","glowna_j1","l1","l2","narzedzie","szafka_z"))*2:g} m','kupić'),
(215,'Przewód zasilający elastyczny 3×1,5 mm²',1,'6 m, w prowadniku X i od zasilacza','kupić'),
(216,'Obudowa zasilacza z dławikami',1,'zakryte zaciski 230 V, przewód z uziemieniem','kupić'),
]
def zbierz(built,asm):
    d=json.load(open(built)); b=[x['id'].split('#')[1] for x in d['bodies']]; f={x['id'].split('#')[1]:x for x in d['bodies']}
    zost=set(b); wyn=[]
    for poz,n,wz,sp,zr,uw in MODEL:
        ile=[x for x in b if any(re.fullmatch(w,x) for w in wz)]
        if poz in(92,93): ile=[x for x in ile if x in zost]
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
    kol={'druk':'DDF1EC','MK3':'FBE6D3','zlecić':'E5E8F5','ciąć':'EFEFEF','toczyć':'EFEFEF'}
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
