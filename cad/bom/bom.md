# BOM

Generowany przez `tools/bom.py` z modelu. Wersja z polem na ceny: [bom.xlsx](bom.xlsx).

## Części z modelu

| Poz. | Nazwa | Szt. | Specyfikacja | Źródło | Uwagi / gdzie |
|---|---|---|---|---|---|
| 1 | Szyna HGR15, 3000 mm | 2 | HIWIN HGR15 lub zamiennik, podziałka 60, końce szlifowane do łączenia | kupić | oś X, góra i dół |
| 2 | Szyna HGR15, 2000 mm | 2 | HIWIN HGR15 lub zamiennik, końce szlifowane do łączenia | kupić | złącza przesunięte względem siebie o 1 m |
| 3 | Szyna HGR15, 1000 mm | 1 | HIWIN HGR15 lub zamiennik, podziałka 60 | kupić | oś Z |
| 4 | Wózek HGH15CA | 6 | klasa C, lekkie napięcie wstępne (Z0/ZA) | kupić | 4 na X, 2 na Z |
| 5 | Płyta wózków X | 2 | aluminium 6061-T6, 276×94×10 z wyciętym narożem, cięcie laserem z DXF, gwinty M4 | zlecić | dwie takie same |
| 6 | Siodło kolumny | 2 | PETG, 6 obrysów, 20 % | druk | dwa takie same; dolne ustawia się w fasolkach blachy |
| 7 | Profil 20×40, L = 1060 mm (kolumna) | 2 | profil konstrukcyjny 20×40 rowek 6, gwinty M6 w rdzeniach obu czół | ciąć | cały robot z jednego przekroju: razem 4,05 m, zamówić 4,2 m |
| 8 | Głowica górna osi Z | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 9 | Głowica dolna osi Z | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 10 | Śruba Tr12×3, L = 1100 mm | 1 | stal, walcowana, końce bez obróbki | kupić | prostość min. 0,3 mm/m |
| 11 | Nakrętka Tr12×3 z kołnierzem | 1 | brąz, korpus Ø22, kołnierz Ø38 | kupić | zmierzyć przed drukiem oprawy (poz. 25) |
| 12 | Sprzęgło 5/12, Ø22×25 | 1 | zaciskowe | kupić |  |
| 13 | Płyta silnika X | 1 | aluminium 6061-T6, 5 mm, cięcie laserem z DXF | zlecić | na dolnej płycie wózków, pod śrubami siodła; zastępuje drukowany wspornik |
| 14 | Silnik X: NEMA23 z enkoderem | 1 | pętla zamknięta, min. 1,2 Nm, wał Ø8, korpus do 80 mm | kupić | ze sterownikiem STEP/DIR 24–48 V |
| 15 | Koło HTD5M, 20 z, pas 15, otwór 8 | 1 | aluminium, 2 wkręty dociskowe | kupić | Ø podziałowa 31,83 |
| 16 | Rolka gładka Ø22, otwór 5, pas 15 | 2 | łożyskowana, z kołnierzami | kupić | opasanie koła X |
| 17 | Pas HTD5M-15 otwarty, z kordem stalowym | 1 | 5,6 m | kupić | pod blatem, stoi na boku w ceowniku poz. 64; w tym 2 odcinki po 50 mm do zacisków |
| 18 | Kotwa pasa i zderzak | 2 | PETG, 6 obrysów, 20 % | druk | lewa i prawa (lustro) |
| 19 | Koryto kabla, 2500 mm | 2 | PVC ok. 40×25 | kupić | pod blatem, prowadnik kablowy leży w środku |
| 20 | Szafka elektroniki | 1 | ASA, 3 obrysy, 20 % | druk |  |
| 21 | Płyta osi Z | 1 | aluminium 6061-T6, 162×100×10, cięcie laserem z DXF, gwinty M5 | zlecić |  |
| 22 | Korpus J1 | 1 | PETG, 6 obrysów, 20 % | druk | druk na boku |
| 23 | Łożysko 6806-2RS | 4 | 30×42×7 | kupić | J1 i J2 |
| 24 | Łożysko 6804-2RS | 2 | 20×32×7 | kupić | J3 |
| 25 | Oprawa nakrętki Z | 1 | PETG, 6 obrysów, 20 % | druk | druk na boku |
| 26 | Łożysko 6001-2RS | 2 | 12×28×8 | kupić | śruba Z |
| 27 | Silnik NEMA17 z MK3 | 5 | silniki X, Y, E z dwóch zestawów | MK3 | J1, J2, J3, Z, posuw; 1 zostaje na zapas |
| 28 | Przekładnia planetarna 5:1 | 2 | StepperOnline EG17-G5, wał 8 | kupić | zmierzyć rozstaw śrub i wpisać w rozstaw_srub (poz. 22 i 36) |
| 29 | Koło HTD3M, 20 z, pas 15, otwór 8 | 2 | aluminium | kupić | J1, J2 |
| 30 | Pas zamknięty HTD3M 339-3M-15 | 1 | 113 z | kupić | C = 80,0 mm |
| 31 | Pas zamknięty HTD3M 435-3M-15 | 1 | 145 z | kupić | C = 130,7 mm |
| 32 | Nasada ramienia | 2 | PETG, 6 obrysów, 20 % | druk |  |
| 33 | Końcówka ramienia L1 (gniazda 6806) | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 34 | Końcówka ramienia L2 (gniazda 6804) | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 35 | Profil 20×40, L = 394 mm (ramię) | 4 | ten sam profil, 12 otworów Ø6 na wylot | ciąć | cztery takie same, wiercić według wzorników A4 |
| 36 | Płyta silnika J2 i J3 | 2 | aluminium 6061-T6, 92×74×5, cięcie laserem z DXF | zlecić | dwie takie same; J2: 190 mm od osi J1, J3: 170 mm od osi J2 |
| 37 | Blacha kolumny | 2 | aluminium 6061-T6, 1060×74×5, cięcie laserem z DXF, 16 gwintów M4 w jednej sztuce | zlecić | dwie takie same, przód i tył kolumny |
| 38 | Wał J1 Ø30/20, L = 145 mm | 1 | rura precyzyjna, Ø30 h7 | ciąć | środkiem idą przewody |
| 39 | Wał J2 Ø30/20, L = 112 mm | 1 | rura precyzyjna, Ø30 h7 | ciąć |  |
| 40 | Wał J3 Ø20/12, L = 132 mm | 1 | rura precyzyjna Ø20 h7, 2 gwinty M4 w ściance | ciąć |  |
| 41 | Koło HTD3M, 90 z, pas 15 | 2 | PETG, 6 obrysów, 20 % | druk | J1, J2 |
| 42 | Pierścień zaciskowy Ø30 | 2 | stal, dwudzielny | kupić | kasuje luz osiowy J1, J2 |
| 43 | Koło GT2, 16 z, otwór 5 | 2 | z osi X i Y MK3 | MK3 | J3, posuw |
| 44 | Pas zamknięty GT2-6, 400 mm | 1 | 200 z | kupić | C = 150,6 mm |
| 45 | Koło J3 GT2, 80 z, z piastą | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 46 | Kołnierz J3 (ISO 9409-1-50-4-M6) | 1 | PETG, 6 obrysów, 20 % | druk | przyłącze innych narzędzi |
| 47 | Korpus chwytaka | 1 | PETG, 6 obrysów, 20 % | druk | pochyla się na osi poz. 71 |
| 48 | Profil 20×40, L = 352 mm (belka) | 1 | ten sam profil, 2 gwinty M6 w jednym czole | ciąć | bez wiercenia, szyna MGN12 na nakrętkach w rowku |
| 49 | Szyna MGN12, 300 mm | 1 | podziałka 25 | kupić | posuw |
| 50 | Wózek MGN12H | 1 | rozstaw śrub 20×20 | kupić |  |
| 51 | Ząb tacy z hakiem | 2 | aluminium 6061-T6, 348×36×5, cięcie laserem z DXF, 2 gwinty M4 | zlecić | dwa takie same; hak na końcu otwiera drzwi X1 i H2D |
| 52 | Szczęka dolna | 1 | PETG, 6 obrysów, 20 % | druk | dwie dolne powierzchnie chwytne, uchwyt serwa i pasa |
| 53 | Szczęka górna | 1 | aluminium 6061-T6, 5 mm, cięcie laserem z DXF | zlecić | dwie górne powierzchnie chwytne |
| 54 | Napinacz posuwu | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 55 | Rolka GT2 na łożysku | 1 | 2 × 623-2RS z podkładkami | kupić |  |
| 56 | Pas GT2-6 otwarty | 1 | 0,85 m, z osi X MK3 | MK3 | posuw |
| 57 | Czujnik PINDA | 1 | z MK3 | MK3 | wykrywa zaczep płyty w szczękach |
| 58 | Płyta robocza PEI | 15 | MK4 254×241, X1 257×257, H2D 350×320 | jest / dokupić | po 1 w drukarce, do 7 czystych MK4/X1 i do 4 H2D w regałach |
| 59 | Zaczep płyty | 15 | stal sprężynowa 1.4310, 1 mm, 33×160, cięcie laserem z DXF | zlecić | po 1 na płytę, klejony na przedniej krawędzi |
| 60 | Podstawa pod H2D | 1 | sklejka 18 mm, wysokość 88 mm | zlecić | podnosi drzwi H2D nad siodło kolumny |
| 61 | Bok regału, rowki ze spadkiem 15° | 4 | sklejka 15 mm, frezowanie | zlecić | para na 7 płyt MK4/X1 i para na 4 płyty H2D |
| 62 | Łącznik regału | 4 | sklejka 15 mm | ciąć | po 2 na regał, dwie długości |
| 63 | Półka na wydruk | 4 | sklejka 12 mm, listwa oporowa z tyłu | ciąć | trzy na płyty MK4/X1, jedna na H2D |
| 64 | Ceownik pasa X, 2500 mm | 2 | PVC lub aluminium 20×10×1,5 | kupić | pod przednią krawędzią blatu, niesie pas |
| 65 | Guma chwytna 19×24×2 | 4 | NBR lub silikon ok. 60 ShA | kupić | 2 na dolnej i 2 na górnej szczęce, klej do gumy |
| 66 | Serwo standard, min. 25 kg·cm przy 6 V | 1 | metalowe zębatki, orczyk 9 mm od osi | kupić | otwiera szczęki; zamykają sprężyny |
| 67 | Sprężyna naciskowa 1,4×10×25 | 2 | 6 zwojów czynnych, ok. 10 N/mm | kupić | trzyma płytę bez zasilania |
| 68 | Oś szczęki Ø5, L = 134 mm | 1 | stal nierdzewna, 2 pierścienie osadcze | ciąć |  |
| 69 | Cięgno M3 z przegubem kulowym | 1 | regulowane, ok. 40 mm | kupić | serwo do szczęki górnej |
| 70 | Widły pochylenia | 1 | PETG, 6 obrysów, 20 % | druk | między kołnierzem J3 a korpusem chwytaka |
| 71 | Oś pochylenia Ø10, L = 118 mm | 1 | stal, h8, 2 pierścienie osadcze zewnętrzne | ciąć | z 2 tulejkami ślizgowymi z kołnierzem 10/12 |
| 72 | Policzek z krzywką | 1 | aluminium 6061-T6, 5 mm, cięcie laserem z DXF | zlecić | krawędź krzywki bez gratu |
| 73 | Policzek bez krzywki | 1 | aluminium 6061-T6, 5 mm, cięcie laserem z DXF | zlecić | oparcie 15° po drugiej stronie |
| 74 | Nośnik szczęk | 1 | aluminium 6061-T6, 5 mm, cięcie laserem z DXF | zlecić | między wózkiem MGN12 a szczęką dolną |
| 75 | Wspornik rolki krzywki | 1 | PETG, 6 obrysów, 20 % | druk |  |
| 76 | Łożysko 625-2RS | 1 | 5×16×5 | kupić | rolka krzywki |
| 77 | Oprawka osi szczęki | 2 | PETG, 6 obrysów, 20 % | druk |  |
| 78 | Ucho na drzwi | 2 | PETG, 6 obrysów, 20 % | druk | klejone do szyby X1 i H2D taśmą VHB |

## Łączniki i drobnica

| Poz. | Nazwa | Szt. | Specyfikacja | Źródło | Uwagi / gdzie |
|---|---|---|---|---|---|
| 101 | Śruba M4×20 ISO 4762 | 166 |  | kupić | szyny X do blatu: po 50 + 33 otwory na stronę |
| 102 | Wkładka gwintowana do drewna M4×10 (typ E) | 166 |  | kupić | szyny X, wpuszczone od góry i od spodu; razem 20 mm w blacie 32 mm |
| 103 | Śruba M4×16 ISO 4762 | 16 |  | kupić | szyna Z do przedniej blachy kolumny |
| 104 | Śruba M4×14 ISO 4762 | 24 |  | kupić | płyty X i płyta Z do wózków |
| 105 | Śruba M5×10 ISO 7380 + podkładka + nakrętka rowkowa M5 (rowek 6) | 48 |  | kupić | blachy kolumny do profili, 4 Nm |
| 106 | Śruba M6×120 ISO 4762 + nakrętka samohamowna + 2 podkładki | 12 |  | kupić | siodła do płyt X na wylot, na dole także przez płytę silnika X |
| 107 | Śruba M5×50 ISO 4762 + podkładka + nakrętka rowkowa M5 (rowek 6) | 8 |  | kupić | siodła do boku kolumny, przez tylną blachę |
| 108 | Śruba M5×25 ISO 4762 + podkładka + nakrętka rowkowa M5 (rowek 6) | 8 |  | kupić | siodła do tyłu kolumny |
| 109 | Śruba M6×35 ISO 4762 + podkładka | 8 |  | kupić | głowice Z do czół profili, 8 Nm |
| 111 | Śruba M5×20 ISO 4762 + nakrętka samohamowna | 4 |  | kupić | silnik X do płyty silnika |
| 112 | Śruba M5×40 ISO 4762 + 2 nakrętki | 2 |  | kupić | osie rolek X |
| 113 | Śruba M5×20 ISO 4762 | 5 |  | kupić | korpus J1 do płyty Z |
| 114 | Śruba M5×30 ISO 4762 | 2 |  | kupić | oprawa nakrętki do płyty Z |
| 115 | Śruba M3×16 ISO 4762 + wkładka mosiężna M3 | 2 |  | kupić | kołnierz nakrętki Tr12 |
| 116 | Śruba M5×100 ISO 4762 + nakrętka samohamowna + 2 podkładki Ø15 | 24 |  | kupić | nasady i końcówki, przez oba profile |
| 117 | Śruba M4×30 ISO 4762 + wkładka mosiężna M4×8 | 8 |  | kupić | koła J1 i J2 do nasad |
| 118 | Śruba M4×10 ISO 4762 + podkładka + nakrętka rowkowa M4 (rowek 6) | 8 |  | kupić | płyty silników J2, J3 w górnych rowkach profili |
| 119 | Śruba M3×14 ISO 4762 + podkładka | 4 |  | kupić | przekładnia J1 |
| 120 | Śruba M3×10 ISO 4762 | 12 |  | kupić | przekładnia J2, silnik J3, silnik posuwu |
| 121 | Śruba M3×14 ISO 4762 (klucz min. 60 mm) | 4 |  | kupić | silnik Z, od dołu głowicy |
| 122 | Śruba M4×16 ISO 4762 | 2 |  | kupić | koło J3 do wału |
| 123 | Śruba M4×25 ISO 4762 + nakrętka samohamowna | 1 |  | kupić | zacisk kołnierza J3 |
| 124 | Śruba M6×25 ISO 4762 + wkładka mosiężna M6×10 | 4 |  | kupić | widły do kołnierza J3 |
| 125 | Śruba M4×8 ISO 4762 + podkładka + nakrętka rowkowa M4 (rowek 6) | 4 |  | kupić | belka w korpusie, od spodu |
| 126 | Śruba M4×16 ISO 4762 + podkładka | 4 |  | kupić | zęby tacy, z boku w gwint w blasze |
| 127 | Śruba M3×8 ISO 4762 + nakrętka rowkowa M3 (rowek 6) | 12 |  | kupić | szyna MGN12 do rowka belki |
| 128 | Śruba M3×14 ISO 4762 + podkładka | 4 |  | kupić | szczęka dolna i nośnik do wózka MGN12 |
| 129 | Śruba M3×20 ISO 4762 + 2 nakrętki | 1 |  | kupić | oś rolki posuwu |
| 131 | Klej epoksydowy odporny na 120 °C | 1 |  | kupić | zaczep do płyty, pas 11 mm odtłuszczony i zmatowiony |
| 132 | Pręt gwintowany M8×100 + 2 nakrętki + podkładki Ø24 | 2 |  | kupić | kotwy pasa, na wylot przez blat |
| 133 | Śruba M5×20 + wkładka do drewna M5×12 + podkładka | 4 |  | kupić | stopy kotew |
| 134 | Śruba M5×20 + wkładka mosiężna M5×8 | 6 |  | kupić | docisk pasa, 3 na kotwę |
| 135 | Płaskownik stalowy 15×2×60 | 2 |  | kupić | docisk pasa |
| 136 | Odbój gumowy M6, Ø20 | 2 |  | kupić | zderzaki końców X |
| 137 | Pierścień zaciskowy Ø12 | 2 |  | kupić | śruba Z nad i pod łożyskiem dolnym |
| 138 | Śruba M5×16 + podkładka + nakrętka rowkowa M5 (rowek 6) | 4 |  | kupić | szafka do kolumny, przez tylną blachę |
| 142 | Śruba M6×16 ISO 4762 | 2 |  | kupić | napinacz do czoła belki |
| 139 | Wkręt do drewna 3,5×16 | 20 |  | kupić | koryta kabla |
| 140 | Wkręt do drewna 4×35 | 24 |  | kupić | regał i półki |
| 143 | Śruba M5×16 ISO 4762 + wkładka mosiężna M5×8 | 6 |  | kupić | policzki do wideł |
| 144 | Śruba M3×16 ISO 4762 + nakrętka | 8 |  | kupić | nośnik do szczęki dolnej, oprawki osi do szczęki górnej |
| 145 | Śruba M3×10 ISO 4762 + nakrętka | 2 |  | kupić | gniazda sprężyn na szczęce górnej, łeb w środku sprężyny |
| 146 | Śruba M4×12 ISO 4762 + wkładka mosiężna M4×8 | 2 |  | kupić | wspornik rolki do nośnika |
| 147 | Śruba M5×25 ISO 4762 + nakrętka samohamowna + podkładka 1 mm | 1 |  | kupić | oś rolki krzywki 625 |
| 148 | Tulejka ślizgowa z kołnierzem 10/12×10 | 2 |  | kupić | oś pochylenia w korpusie |
| 149 | Pierścień osadczy zewnętrzny Ø10 (DIN 471) i Ø5 (DIN 6799) | 4 |  | kupić | po 2 na oś pochylenia i oś szczęki |
| 150 | Śruba M4×16 ISO 4762 + nakrętka | 4 |  | kupić | serwo do szczęki dolnej |
| 151 | Taśma VHB 3M, 1 mm | 1 |  | kupić | ucha na drzwi, 2 × 50×40 mm |
| 152 | Wkręt do drewna 3,5×16 | 20 |  | kupić | ceownik pasa do blatu |
| 141 | Kątownik stalowy 100×100 z kołkami i śrubami | 4 |  | kupić | stół do ściany lub podłogi, żeby się nie przechylił |

## Elektronika

| Poz. | Nazwa | Szt. | Specyfikacja | Źródło | Uwagi / gdzie |
|---|---|---|---|---|---|
| 201 | ESP32-S3-DevKitC-1 | 1 |  | kupić | sterowanie |
| 202 | Sterownik TMC2209 z radiatorem | 6 |  | kupić | J1, J2, J3, Z, posuw + 1 zapas; Einsy ma tylko 4 kanały |
| 203 | Sterownik silnika X (pętla zamknięta, 24–48 V) | 1 |  | kupić | zwykle w zestawie z poz. 14 |
| 204 | Płytka nośna sterowników | 1 |  | kupić | uniwersalna, listwy goldpin, kondensatory 100 µF/50 V na każdy sterownik |
| 205 | Zasilacz 24 V, 350 W | 1 |  | kupić | np. MeanWell LRS-350-24, pod blatem w środku długości |
| 206 | Przetwornica 24 V na 5 V, 3 A | 1 |  | kupić |  |
| 216 | Przetwornica 24 V na 6 V, 5 A | 1 |  | kupić | serwo szczęk |
| 207 | Konwerter poziomów 3,3/5 V, 4 kanały | 1 |  | kupić | PINDA i wejścia sterownika X |
| 208 | Wyłącznik krańcowy | 7 |  | kupić | X (2 końce), Z (2 końce), J1, J2, J3 |
| 209 | Przycisk bezpieczeństwa NC z ryglem | 2 |  | kupić | oba końce stołu |
| 210 | Stycznik lub przekaźnik 24 V, 20 A | 1 |  | kupić | odcina zasilanie napędów |
| 211 | Bezpieczniki 10 A i 5 A z gniazdami | 2 |  | kupić |  |
| 212 | Prowadnik kablowy, wnętrze ok. 15×20 mm | 1 |  | kupić | 2,8 m, zasilanie od środka szyny |
| 213 | Przewód silikonowy lub elastyczny 4×0,5 mm² | 1 |  | kupić | 15 m |
| 215 | Obudowa zasilacza z dławikami | 1 |  | kupić | zakryte zaciski 230 V, przewód z uziemieniem |
| 214 | Przewód zasilający elastyczny 3×1,5 mm² | 1 |  | kupić | 6 m |
