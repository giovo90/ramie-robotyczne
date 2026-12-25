# BOM

Generowany przez `tools/bom.py` z modelu. Wersja z polem na ceny: [bom.xlsx](bom.xlsx).

## Części z modelu

| Poz. | Nazwa | Szt. | Specyfikacja | Źródło | Uwagi / gdzie |
|---|---|---|---|---|---|
| 1 | Szyna HGR15, 3000 mm | 2 | HIWIN HGR15 lub zamiennik, podziałka 60, końce szlifowane do łączenia | kupić | oś X, góra i dół |
| 2 | Szyna HGR15, 2000 mm | 2 | HIWIN HGR15 lub zamiennik, końce szlifowane do łączenia | kupić | złącza przesunięte względem siebie o 1 m |
| 3 | Szyna HGR15, 1000 mm | 1 | HIWIN HGR15 lub zamiennik, podziałka 60 | kupić | oś Z |
| 4 | Wózek HGH15CA | 6 | klasa C, lekkie napięcie wstępne (Z0/ZA) | kupić | 4 na X, 2 na Z |
| 5 | Płyta wózków X | 4 | EN AW-6082-T6, 5 mm, laser z DXF, 276×94, gwinty M4 | zlecić | po dwie jedna na drugiej, u góry i u dołu |
| 6 | Siodło kolumny górne | 1 | PETG, 6 obrysów, 20 % | druk | tył obniżony o 56 pod wysunięty stół MK4 |
| 7 | Siodło kolumny dolne | 1 | PETG, 6 obrysów, 20 % | druk | ustawia się w fasolkach blachy, pionuje kolumnę |
| 8 | Profil 20×40, L = 1060 mm (kolumna) | 2 | profil konstrukcyjny 20×40 rowek 6, gwinty M6 w rdzeniach obu czół | ciąć | cały robot z jednego przekroju: razem 4,05 m, zamówić 4,2 m |
| 9 | Blacha kolumny | 2 | EN AW-6082-T6, 5 mm, laser z DXF, 1060×74, 16 gwintów M4 w jednej sztuce | zlecić | dwie takie same, przód i tył |
| 10 | Głowica górna osi Z | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 11 | Głowica dolna osi Z | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 12 | Śruba Tr12×3, L = 1100 mm | 1 | stal, walcowana, końce bez obróbki | kupić | prostość min. 0,3 mm/m |
| 13 | Nakrętka Tr12×3 z kołnierzem | 1 | brąz, korpus Ø22, kołnierz Ø38 | kupić | zmierzyć przed drukiem oprawy (poz. 24) |
| 14 | Sprzęgło 5/12, Ø22×25 | 1 | zaciskowe | kupić |  |
| 15 | Płyta silnika X | 1 | EN AW-6082-T6, 5 mm, laser z DXF, gwinty M5, 4 pogłębienia | zlecić | na dolnym siodle |
| 16 | Silnik X: NEMA23 z enkoderem | 1 | pętla zamknięta, min. 1,2 Nm, wał Ø8, korpus do 80 mm | kupić | ze sterownikiem STEP/DIR 24–48 V |
| 17 | Koło HTD5M, 20 z, pas 15, otwór 8 | 1 | aluminium, 2 wkręty dociskowe | kupić | Ø podziałowa 31,83 |
| 18 | Rolka gładka Ø22, otwór 5, pas 15 | 2 | łożyskowana, z kołnierzami | kupić | opasanie koła X |
| 19 | Pas HTD5M-15 otwarty, z kordem stalowym | 1 | 5,6 m | kupić | pod blatem, stoi na boku w ceowniku poz. 20; w tym 2 odcinki po 50 mm do zacisków |
| 20 | Ceownik pasa X, 2500 mm | 2 | PVC lub aluminium 20×10×1,5 | kupić | pod przednią krawędzią blatu, niesie pas |
| 21 | Kotwa pasa i zderzak | 2 | PETG, 6 obrysów, 20 % | druk | lewa i prawa (lustro) |
| 22 | Szafka elektroniki | 1 | ASA, 3 obrysy, 20 % | druk |  |
| 23 | Płyta osi Z | 2 | EN AW-6082-T6, 5 mm, laser z DXF, 162×115, gwinty M6 i M5 | zlecić | dwie jedna na drugiej, gwintować razem |
| 24 | Oprawa nakrętki Z | 1 | PETG, 6 obrysów, 20 % | druk | druk na boku |
| 25 | Łożysko 6001-2RS | 2 | 12×28×8 | kupić | śruba Z |
| 26 | Korpus J1, połówka tylna | 1 | PETG, 6 obrysów, 20 % | druk | gniazda łożysk otwarte do góry, bez podpór |
| 27 | Korpus J1, połówka przednia | 1 | PETG, 6 obrysów, 20 % | druk | sześć śrub M6×120 ściska połówki na łożyskach |
| 28 | Łożysko 6806-2RS | 4 | 30×42×7 | kupić | J1 i J2 |
| 29 | Łożysko 6804-2RS | 2 | 20×32×7 | kupić | J3 |
| 30 | Wał J1, L = 168 mm | 1 | rura Ø32/20 podtoczona na Ø30 h7 na obu końcach, środek Ø32 na długości 83 | toczyć | grubszy środek opiera się o bieżnie wewnętrzne |
| 31 | Wał J2, L = 113 mm | 1 | rura Ø32/20 podtoczona na Ø30 h7, środek Ø32 na długości 28 | toczyć | jak J1 |
| 32 | Wał J3, L = 133 mm | 1 | rura Ø22/14 podtoczona na Ø20 h7, środek Ø22 na długości 28 | toczyć | środkiem idą przewody chwytaka |
| 33 | Dystans łożysko–koło Ø30/35×5 | 2 | aluminium, toczony | toczyć | między bieżnią wewnętrzną a kołem; luz osiowy kasują podkładki DIN 988 |
| 34 | Dystans łożysko–koło Ø20/25×5 | 1 | aluminium, toczony | toczyć | J3 |
| 35 | Nasada ramienia (górna część węzła) | 2 | PETG, 6 obrysów, 20 % | druk | zaciska wał, koło przykręcane od spodu |
| 36 | Końcówka L1, połówka (gniazda 6806) | 2 | PETG, 6 obrysów, 20 % | druk | dolna część węzła J2, lewa i prawa (lustro) |
| 37 | Końcówka L2, połówka (gniazda 6804) | 2 | PETG, 6 obrysów, 20 % | druk | dolna część węzła J3, lewa i prawa (lustro) |
| 38 | Profil 20×40, L = 394 mm (ramię) | 4 | ten sam profil, 12 otworów Ø6 na wylot | ciąć | cztery takie same, wiercić według wzorników A4 |
| 39 | Koło HTD3M, 90 z, pas 15, z krzywką krańcówki | 2 | PETG, 6 obrysów, 20 % | druk | J1, J2; przykręcane 4 × M4 do nasady |
| 40 | Koło J3 GT2, 80 z, z krzywką krańcówki | 1 | PETG, 6 obrysów, 20 % | druk | przykręcane 4 × M4 do piasty |
| 41 | Piasta koła J3 | 1 | PETG, 6 obrysów, 20 % | druk | zacisk na wale J3 |
| 42 | Kołnierz J3 (ISO 9409-1-50-4-M6) | 1 | PETG, 6 obrysów, 20 % | druk | przyłącze innych narzędzi |
| 43 | Płyta silnika J1 | 1 | EN AW-6082-T6, 5 mm, laser z DXF, 100×70 | zlecić | fasolki ±4 napinają pas |
| 44 | Płyta silnika J2 i J3 | 2 | EN AW-6082-T6, 5 mm, laser z DXF, 92×74 | zlecić | dwie takie same, przesuw w rowkach profili napina pas |
| 45 | Silnik NEMA17 z MK3 | 5 | silniki X, Y, E z dwóch zestawów | MK3 | J1, J2, J3, Z, posuw; 1 zostaje na zapas |
| 46 | Przekładnia planetarna 5:1 | 3 | StepperOnline EG17-G5, wał 8 | kupić | J1, J2, posuw; zmierzyć rozstaw śrub i wpisać w rozstaw_srub |
| 47 | Koło HTD3M, 20 z, pas 15, otwór 8 | 2 | aluminium | kupić | J1, J2 |
| 48 | Pas zamknięty HTD3M 339-3M-15 | 1 | 113 z | kupić | C = 80,0 mm |
| 49 | Pas zamknięty HTD3M 435-3M-15 | 1 | 145 z | kupić | C = 130,7 mm |
| 50 | Koło GT2, 16 z, otwór 5 | 1 | z osi X lub Y MK3 | MK3 | J3 |
| 51 | Pas zamknięty GT2-6, 400 mm | 1 | 200 z | kupić | C = 150,6 mm |
| 52 | Widły pochylenia | 1 | PETG, 6 obrysów, 20 % | druk | między kołnierzem J3 a korpusem chwytaka |
| 53 | Policzek ze zderzakiem prostowania | 1 | EN AW-6082-T6, 5 mm, laser z DXF | zlecić | niesie klocek śruby prostowania |
| 54 | Policzek prosty | 1 | EN AW-6082-T6, 5 mm, laser z DXF | zlecić |  |
| 55 | Klocek śruby prostowania | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 56 | Oś pochylenia Ø10, L = 118 mm | 1 | stal, h8, 2 pierścienie osadcze zewnętrzne | ciąć | z 2 tulejkami ślizgowymi z kołnierzem 10/12 |
| 57 | Korpus chwytaka | 1 | PETG, 6 obrysów, 20 % | druk | pochyla się na osi poz. 56 |
| 58 | Profil 20×40, L = 352 mm (belka) | 1 | ten sam profil, 2 gwinty M6 w jednym czole | ciąć | bez wiercenia, szyna MGN12 na nakrętkach w rowku |
| 59 | Szyna MGN12, 300 mm | 1 | podziałka 25 | kupić | posuw |
| 60 | Wózek MGN12H | 1 | rozstaw śrub 20×20 | kupić |  |
| 61 | Ząb tacy z hakiem | 2 | EN AW-6082-T6, 5 mm, laser z DXF, 348×36, 2 gwinty M4 | zlecić | dwa takie same; hak na końcu otwiera drzwi X1 i H2D |
| 62 | Nośnik szczęk | 1 | EN AW-6082-T6, 5 mm, laser z DXF, gwinty M3, pogłębienia | zlecić | między wózkiem MGN12 a szczęką dolną |
| 63 | Szczęka dolna | 1 | PETG, 6 obrysów, 20 % | druk | dwie dolne powierzchnie chwytne, zacisk pasa i serwo |
| 64 | Szczęka górna | 1 | EN AW-6082-T6, 5 mm, laser z DXF | zlecić | dwie górne powierzchnie chwytne |
| 65 | Popychacz prostowania | 1 | PETG, 6 obrysów, 20 % | druk | na nośniku szczęk, ostatnie 16 mm posuwu prostuje tacę |
| 66 | Oprawka osi szczęki | 2 | PETG, 6 obrysów, 20 % | druk |  |
| 67 | Napinacz posuwu | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 68 | Koło GT2, 20 z, pas 9, otwór 8 | 1 | aluminium | kupić | posuw, na wale przekładni |
| 69 | Rolka GT2 na łożysku, 20 z, pas 9, otwór 5 | 1 |  | kupić | posuw |
| 70 | Pas GT2-9 otwarty | 1 | 0,85 m, kord szklany lub stalowy | kupić | posuw |
| 71 | Czujnik PINDA | 2 | z MK3 | MK3 | jeden wykrywa zaczep płyty w szczękach, drugi pozycję kolumny na X |
| 72 | Guma chwytna 19×24×2 | 4 | NBR lub silikon ok. 60 ShA | kupić | 2 na dolnej i 2 na górnej szczęce, klej do gumy |
| 73 | Serwo standard, min. 25 kg·cm przy 6 V | 1 | metalowe zębatki, orczyk 9 mm od osi | kupić | otwiera szczęki; zamykają sprężyny |
| 74 | Sprężyna naciskowa 1,4×10×25 | 2 | 6 zwojów czynnych, ok. 10 N/mm | kupić | trzyma płytę bez zasilania |
| 75 | Oś szczęki Ø5, L = 134 mm | 1 | stal nierdzewna, 2 pierścienie osadcze | ciąć |  |
| 76 | Cięgno M3 z przegubem kulowym | 1 | regulowane, ok. 40 mm | kupić | serwo do szczęki górnej |
| 77 | Mikroprzełącznik KW12-3 z rolką | 7 | 5 A, styki NO/NC, rozstaw otworów 9,5 mm | kupić | J1, J2, J3, taca 0° i 15°, końce Z |
| 78 | Uchwyt krańcówki 35 mm | 5 | PETG, 6 obrysów, 20 % | druk | jeden plik na 5 miejsc |
| 79 | Uchwyt krańcówki tacy 0° | 1 | PETG, 6 obrysów, 20 % | druk | ten sam plik, inne parametry |
| 80 | Uchwyt krańcówki tacy 15° | 1 | PETG, 6 obrysów, 20 % | druk | ten sam plik, inne parametry |
| 81 | Uchwyt prowadnika X i czujnika PINDA | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 82 | Flaga pozycji X | 11 | PETG, 6 obrysów, 20 % | druk | pod blatem przy każdej stacji i jedna bazowa |
| 83 | Prowadnik kablowy X, wnętrze 15×30, R38 | 1 | 2,4 m | kupić | leży w korycie pod blatem |
| 84 | Prowadnik kablowy Z, wnętrze 15×30, R38 | 1 | 0,55 m | kupić | ten sam typ co na X, razem 3 m |
| 85 | Prowadnik kablowy posuwu, wnętrze 10×10, R18 | 1 | 0,25 m | kupić |  |
| 86 | Koryto prowadnika X, 60×40 | 2 | PVC, 2390 i 2610 mm, bez pokrywy | kupić | z dwóch odcinków, wisi na poz. 87 |
| 87 | Wieszak koryta | 10 | PETG, 6 obrysów, 20 % | druk | 5 krótkich i 5 długich |
| 88 | Uchwyt stały prowadnika Z | 1 | PETG, 6 obrysów, 20 % | druk | na kolumnie |
| 89 | Ramię prowadnika Z | 1 | PETG, 6 obrysów, 20 % | druk | na oprawie nakrętki, ma listwę krańcówek Z |
| 90 | Uchwyt stały prowadnika posuwu | 1 | PETG, 6 obrysów, 20 % | druk | na belce |
| 91 | Uchwyt ruchomy prowadnika posuwu | 1 | PETG, 6 obrysów, 20 % | druk | na szczęce dolnej |
| 92 | Płyta robocza PEI | 15 | MK4 254×241, X1 257×257, H2D 350×320 | jest / dokupić | po 1 w drukarce, do 7 czystych MK4/X1 i do 4 H2D w regałach |
| 93 | Zaczep płyty | 15 | stal sprężynowa 1.4310, 1 mm, 33×160, laser z DXF | zlecić | po 1 na płytę, klejony na przedniej krawędzi; jedyna część z innej blachy |
| 94 | Ucho na drzwi | 2 | PETG, 6 obrysów, 20 % | druk | klejone do szyby X1 i H2D taśmą VHB |
| 95 | Bok regału, rowki ze spadkiem 15° | 4 | PETG, 6 obrysów, 20 % | druk | para na 7 płyt MK4/X1 i para na 4 płyty H2D |
| 96 | Łącznik regału | 4 | PETG, 6 obrysów, 20 % | druk | po 2 na regał, dwie długości |
| 97 | Półka odkładcza, połówka | 6 | PETG, 6 obrysów, 20 % | druk | trzy półki na płyty MK4/X1 |
| 98 | Półka odkładcza H2D, połówka | 2 | PETG, 6 obrysów, 20 % | druk | jedna półka na płyty H2D |
| 99 | Ogranicznik półki | 4 | PETG, 6 obrysów, 20 % | druk | fasolki ±4 |

## Łączniki i drobnica

| Poz. | Nazwa | Szt. | Specyfikacja | Źródło | Uwagi / gdzie |
|---|---|---|---|---|---|
| 101 | Śruba M2×14 ISO 4762 + nakrętka, podkładka | 14 |  | kupić | mikroprzełączniki, fasolki ±8 |
| 102 | Śruba M3×10 ISO 10642 + wkładka mosiężna M3×5 | 2 |  | kupić | szczęka dolna do nośnika, od spodu |
| 103 | Śruba M3×10 ISO 4762 | 6 |  | kupić | przekładnia J1; szczęka dolna do nośnika, gwint w blasze |
| 104 | Śruba M3×10 ISO 4762 + podkładka | 4 |  | kupić | przekładnia posuwu, fasolki ±3 do naciągu pasa |
| 105 | Śruba M3×10 ISO 4762 + nakrętka rowkowa M3 | 12 |  | kupić | szyna MGN12 do rowka belki |
| 106 | Śruba M3×10 ISO 4762 + nakrętka | 2 |  | kupić | gniazda sprężyn na szczęce górnej, łeb w środku sprężyny |
| 107 | Śruba M3×12 ISO 4762 + wkręca się w wydruk | 2 |  | kupić | serwo do szczęki dolnej |
| 108 | Śruba M3×14 ISO 4762 | 4 |  | kupić | silnik Z, od dołu głowicy |
| 109 | Śruba M3×14 ISO 4762 + podkładka | 4 |  | kupić | szczęka dolna i nośnik do wózka MGN12 |
| 110 | Śruba M3×16 ISO 4762 + wkręca się w wydruk | 3 |  | kupić | obejma czujnika pozycji X; serwo i uchwyt prowadnika posuwu |
| 111 | Śruba M3×16 ISO 4762 + nakrętka | 4 |  | kupić | oprawki osi do szczęki górnej |
| 112 | Śruba M3×8 ISO 7380 | 8 |  | kupić | przekładnia J2 i silnik J3, niski łeb pod pasem |
| 113 | Śruba M4×10 ISO 4762 + podkładka, nakrętka rowkowa M4 | 8 |  | kupić | płyty silników J2 i J3 w rowkach profili, przesuw napina pas |
| 114 | Śruba M4×10 ISO 4762 + podkładka, wkładka M4×8 (osie Z: nakrętka rowkowa M4) | 14 |  | kupić | uchwyty krańcówek, fasolki ±4 |
| 115 | Śruba M4×10 ISO 7380 + wkładka mosiężna M4×8 | 1 |  | kupić | kowadełko popychacza, styk ze śrubą prostowania |
| 116 | Śruba M4×12 ISO 10642 + wkładka mosiężna M4×8 | 2 |  | kupić | popychacz do nośnika, łeb stożkowy |
| 117 | Śruba M4×12 ISO 4762 + podkładka, wkładka mosiężna M4×8 | 8 |  | kupić | ograniczniki półek, fasolki ±4 |
| 118 | Śruba M4×14 ISO 4762 + podkładka | 28 |  | kupić | płyty X (2 × 5 mm) do wózków, otwory Ø5 pozwalają ustawić prostopadłość; płyty Z (2 × 5 mm) do wózków; zęby tacy, otwory 4,8 na ustawienie wysokości |
| 119 | Śruba M4×14 ISO 4762 | 16 |  | kupić | szyna Z do gwintów przedniej blachy |
| 120 | Śruba M4×14 ISO 4762 + podkładka, nakrętka rowkowa M4 | 4 |  | kupić | belka w korpusie, od spodu |
| 121 | Śruba M4×16 ISO 4762 + podkładka | 2 |  | kupić | uchwyt prowadnika X i czujnika, gwint w płycie |
| 122 | Śruba M4×20 ISO 4762 + wkładka do drewna M4×10 | 166 |  | kupić | szyny X do blatu |
| 123 | Śruba M4×20 ISO 4762 + wkładka mosiężna M4×8, wiercić kołnierz | 2 |  | kupić | kołnierz nakrętki Tr12 |
| 124 | Śruba M4×20 ISO 4762 + wkładka mosiężna M4×8 | 4 |  | kupić | koło J3 do piasty, od spodu |
| 125 | Śruba M4×25 ISO 4762 + wkładka mosiężna M4×8 | 8 |  | kupić | koła J1 i J2 do nasad, od spodu |
| 126 | Śruba M4×30 ISO 4762 + nakrętka samohamowna | 1 |  | kupić | zacisk kołnierza J3 |
| 127 | Śruba M4×35 ISO 4762 + nakrętka samohamowna | 1 |  | kupić | zacisk piasty J3 |
| 128 | Śruba M4×40 ISO 4762 + wkładka mosiężna M4×8 | 4 |  | kupić | ramię prowadnika Z |
| 129 | Śruba M4×8 ISO 10642 + nakrętka rowkowa M4 | 1 |  | kupić | uchwyt stały prowadnika posuwu |
| 130 | Śruba M5×10 ISO 7380 + nakrętka rowkowa M5 | 40 |  | kupić | przednia blacha kolumny; tylna blacha kolumny |
| 131 | Śruba M5×100 ISO 4762 + nakrętka samohamowna, 2 podkładki Ø15 | 24 |  | kupić | nasady ramion, przez oba profile; zaciskają wał; końcówki ramion, przez oba profile; ściskają połówki na łożyskach |
| 132 | Śruba M5×12 ISO 4762 + nakrętka rowkowa M5 | 2 |  | kupić | uchwyt stały prowadnika Z |
| 133 | Śruba M5×12 ISO 4762 + wkładka mosiężna M5×8 | 2 |  | kupić | klocek zderzaka do policzka |
| 134 | Śruba M5×14 ISO 4762 + podkładka, nakrętka rowkowa M5 | 4 |  | kupić | szafka do kolumny, przez tylną blachę |
| 135 | Śruba M5×16 ISO 4762 + wkładka mosiężna M5×8 | 6 |  | kupić | policzki do wideł |
| 136 | Śruba M5×16 ISO 4762 + nakrętka, 2 podkładki | 12 |  | kupić | połówki półki |
| 137 | Śruba M5×20 ISO 10642 + nakrętka samohamowna | 4 |  | kupić | silnik X, łby wpuszczone, bo nad nimi biegnie pas |
| 138 | Śruba M5×20 ISO 4762 + wkładka do drewna M5×12, podkładka | 4 |  | kupić | stopy kotew |
| 139 | Śruba M5×20 ISO 4762 + wkładka mosiężna M5×8 | 6 |  | kupić | docisk pasa X |
| 140 | Śruba M5×20 ISO 4762 + nakrętka | 1 |  | kupić | oś rolki posuwu w fasolce ±3 |
| 141 | Śruba M5×25 ISO 4762 + podkładka, nakrętka rowkowa M5 | 8 |  | kupić | siodła do tyłu kolumny |
| 142 | Śruba M5×25 ISO 4762 + podkładka, tulejka dystansowa 5/8×4 | 2 |  | kupić | osie rolek X, gwint w płycie |
| 143 | Śruba M5×25 ISO 4762 + podkładka | 3 |  | kupić | oprawa nakrętki do płyt Z |
| 144 | Śruba M5×25 ISO 4762 + nakrętka samohamowna, 2 podkładki | 4 |  | kupić | płyta silnika J1, fasolki ±4 do naciągu pasa |
| 145 | Śruba M5×25 ISO 4762 + podkładka, wkładka mosiężna M5×8 | 16 |  | kupić | boki regałów do łączników |
| 146 | Śruba M5×50 ISO 4762 + podkładka, nakrętka rowkowa M5 | 8 |  | kupić | siodła do boku kolumny, fasolki w blasze ±2,5 |
| 147 | Śruba M6×110 ISO 4762 + nakrętka samohamowna, 2 podkładki | 3 |  | kupić | górne siodło do płyt X |
| 148 | Śruba M6×12 ISO 4026 + wkładka mosiężna M6×6 | 8 |  | kupić | poziomowanie regałów |
| 149 | Śruba M6×120 ISO 4762 + nakrętka samohamowna, 2 podkładki | 6 |  | kupić | dolne siodło i płyta silnika X do płyt X |
| 150 | Śruba M6×120 ISO 4762 + podkładka Ø18 DIN 9021 | 6 |  | kupić | obie połówki korpusu J1 do gwintów w płytach Z |
| 151 | Śruba M6×20 ISO 4762 | 2 |  | kupić | napinacz do czoła belki |
| 152 | Śruba M6×25 ISO 4762 + wkładka mosiężna M6×10 | 4 |  | kupić | widły do kołnierza J3 |
| 153 | Śruba M6×35 ISO 4762 + podkładka | 8 |  | kupić | głowica górna do czół profili; głowica dolna do czół profili |
| 154 | Śruba M6×45 ISO 4017 + 2 nakrętki | 1 |  | kupić | śruba prostowania, ustawia poziom tacy (1 obrót = 0,9°) |
| 155 | Śruba M6×45 ISO 4017 + nakrętka, wkładka mosiężna M6×10 | 2 |  | kupić | śruby kąta chwytania 15° (1 obrót = 1,1°) |
| 156 | Śruba M6×55 ISO 4762 + nakrętka samohamowna, 2 podkładki | 3 |  | kupić | górne siodło do płyt X, obniżony tył |
| 157 | Śruba M6×8 ISO 4017 + wkładka mosiężna M6×6 | 11 |  | kupić | cel czujnika pozycji X, regulacja odległości |
| 158 | Śruba M8×90 ISO 4762 + nakrętka, 2 podkładki Ø24 | 2 |  | kupić | kotwy pasa, na wylot przez blat |
| 159 | Wkręt do drewna 4×20 | 22 |  | kupić | flagi pozycji do blatu |
| 160 | Wkręt do drewna 4×25 | 44 |  | kupić | wieszaki koryta do blatu; regały do blatu, fasolki ±5; półki do blatu, fasolki ±4 |
| 161 | Pierścień zaciskowy Ø12 | 2 |  | kupić | śruba Z nad i pod łożyskiem dolnym |
| 162 | Podkładki pasowane DIN 988 30×42 i 20×28, zestaw 0,1–0,5 | 1 |  | kupić | luz osiowy J1, J2, J3 pod dystansem |
| 163 | Tulejka ślizgowa z kołnierzem 10/12×10 | 2 |  | kupić | oś pochylenia w korpusie |
| 164 | Pierścień osadczy zewnętrzny Ø10 (DIN 471) i Ø5 (DIN 6799) | 4 |  | kupić | po 2 na oś pochylenia i oś szczęki |
| 165 | Płaskownik stalowy 15×2×60 | 2 |  | kupić | docisk pasa X |
| 166 | Odbój gumowy M6, Ø20 | 2 |  | kupić | zderzaki końców X |
| 167 | Klej epoksydowy odporny na 120 °C | 1 |  | kupić | zaczep do płyty, pas 11 mm odtłuszczony i zmatowiony |
| 168 | Taśma VHB 3M, 1 mm | 1 |  | kupić | ucha na drzwi, 2 × 50×40 mm |
| 169 | Wkręt do drewna 3,5×16 | 20 |  | kupić | ceownik pasa do blatu |
| 170 | Opaska kablowa 2,5×100 | 60 |  | kupić | przewody co ok. 80 mm |
| 171 | Kątownik stalowy 100×100 z kołkami i śrubami | 4 |  | kupić | stół do ściany lub podłogi, żeby się nie przechylił |

## Elektronika

| Poz. | Nazwa | Szt. | Specyfikacja | Źródło | Uwagi / gdzie |
|---|---|---|---|---|---|
| 201 | ESP32-S3-DevKitC-1 | 1 |  | kupić | sterowanie |
| 202 | Sterownik TMC2209 z radiatorem | 6 |  | kupić | J1, J2, J3, Z, posuw + 1 zapas; prąd posuwu ograniczyć do 60 % |
| 203 | Sterownik silnika X (pętla zamknięta, 24–48 V) | 1 |  | kupić | zwykle w zestawie z poz. 16 |
| 204 | Płytka nośna sterowników | 1 |  | kupić | uniwersalna, listwy goldpin, kondensatory 100 µF/50 V na każdy sterownik |
| 205 | Zasilacz 24 V, 350 W | 1 |  | kupić | np. MeanWell LRS-350-24, pod blatem w środku długości |
| 206 | Przetwornica 24 V na 5 V, 3 A | 1 |  | kupić |  |
| 207 | Przetwornica 24 V na 6 V, 5 A | 1 |  | kupić | serwo szczęk |
| 208 | Konwerter poziomów 3,3/5 V, 4 kanały | 2 |  | kupić | dwie PINDY i wejścia sterownika X |
| 209 | Ekspander wejść MCP23017 | 1 |  | kupić | 7 krańcówek; ESP32 ma za mało wolnych wejść |
| 210 | Przycisk bezpieczeństwa NC z ryglem | 2 |  | kupić | oba końce stołu |
| 211 | Stycznik lub przekaźnik 24 V, 20 A | 1 |  | kupić | odcina zasilanie napędów |
| 212 | Bezpieczniki 10 A i 5 A z gniazdami | 2 |  | kupić |  |
| 213 | Przewód silikonowy lub do prowadników 4×0,34 mm² | 1 |  | kupić | silniki, ok. 13.5 m (w wiązkach kilka żył obok siebie) |
| 214 | Przewód czujnikowy 3×0,14 mm² | 1 |  | kupić | krańcówki, PINDA, serwo, ok. 11 m |
| 215 | Przewód zasilający elastyczny 3×1,5 mm² | 1 |  | kupić | 6 m, w prowadniku X i od zasilacza |
| 216 | Obudowa zasilacza z dławikami | 1 |  | kupić | zakryte zaciski 230 V, przewód z uziemieniem |
