# Analiza

## Kolizje

Siatki 3D wszystkich części, 13 przejazdów po 160–196 położeń i 2 pozycje skrajne, z bryłą wydruku 240×230×200 tam, gdzie wydruk jest na tacy. Wynik: 0 kolizji ([log](wyniki/kolizje.txt)). Sprawdzone: drukarki 1–4 → półki, regał → drukarki 1–4, ±400 mm w trzech miejscach szyny, zasięg 600 i 200.

Osie poruszane niezależnie mogą się zderzyć. Program sterujący musi trzymać się tych trajektorii albo mieć strefy zakazane.

## Wytrzymałość

Solver w artefakcie, wymagany współczynnik 2. Obciążenia zmienia się suwakiem na karcie każdego testu.

Wydruki liczone dla 6 obrysów i 20 % wypełnienia.

| Część | Materiał | v3 (60–100 %) | v4 (20 %) |
|---|---|---|---|
| Nasada ramienia | PETG | 6,9 | 4,2 |
| Korpus J1 | PETG | 2,9 | 2,4 |
| Siodło kolumny | PETG | 3,7 | 2,5 |
| Końcówka ramienia | PETG | 2,5 | 2,6 |
| Korpus podajnika | PETG | 2,4 | 2,9 |
| Zabierak | PETG | 46 | 26 |
| Kołnierz J3 | PETG | 4,3 | 2,3 |
| Wspornik silnika X | PETG | 3,1 | 2,3 |
| Oprawa nakrętki Z | PETG | 3,1 | 2,2 |
| Kotwa pasa, najazd 23 kg przy 0,5 m/s | PETG | 2,4 | 2,6 |
| Płyta wózków X | 6061-T6 | 6,2 | 6,0 |
| Blacha kolumny pod szyną Z | 6061-T6 | – | 8,5 |
| Profil ramienia 20×40 | 6063-T66 | 7,9 (rura) | 6,5 (oszacowanie, siatka zgrubna) |
| Ząb tacy | 6061-T6 | – | 69 |
| Nakładka stopki | 1.4310 | 5,8 | 5,8 |
| Blat | sklejka | 20, ugięcie 0,96 mm | 20, ugięcie 0,96 mm |

Blachy z 5754-H22 zamiast 6061-T6 mają współczynnik co najmniej 2,8.

Dla wydruków współczynniki dotyczą typowej jakości. Przy złym spajaniu warstw kołnierz J3 pęka przy 0,91 zakładanego obciążenia, a wspornik X i oprawa nakrętki przy 0,74 i 0,67 obciążenia od zablokowanego napędu.

Kolumna jako całość: naprężenie od zginania około 3 MPa, więc o wymiarach decyduje sztywność. Kotwa pasa wymaga dokręcenia pręta M8 momentem około 3 Nm (2 kN).

Drugi, niezależny solver (`mes.py`, gmsh + scikit-fem) policzył 9 części z pełną skorupą 2,7 mm i kratką 20 % w środku. Przemieszczenia wydruków wychodzą w nim 1,4–2,9 razy mniejsze niż w artefakcie, który uwzględnia długotrwałe obciążenie. Do ugięcia całego robota przyjęto mnożnik 2,5.

## Masy

| | v3 | v4 |
|---|---|---|
| Całość jeżdżąca po szynie X | 22,0 kg | 22,4 kg |
| Zespół osi Z z ramieniem | 7,9 kg | 8,3 kg |
| Ramię od J1 | 5,3 kg | 5,65 kg |
| Narzędzie od J3 | 1,7 kg | 1,8 kg |
| Moment gnący w J1 z ładunkiem | 32,9 Nm | 34,4 Nm |

## Ugięcie końcówki przy 1,39 kg

| Położenie | v3 | v4 | v4, tylko od ładunku |
|---|---|---|---|
| Przy drukarce | 5,3 mm | 7,5 mm | 3,8 mm |
| Przed krawędzią, +400 | 13,1 mm | 20,4 mm | 7,4 mm |
| Przed krawędzią, −400 | 13,7 mm | 20,7 mm | 7,5 mm |
| 600 w głąb | 10,6 mm | 16,0 mm | 6,8 mm |

Wzrost pochodzi z wydruków 20 %, nie z profilu: sama kolumna ugina się o połowę mniej niż w v3 (0,8 zamiast 1,5 mm). Wartości v3 są przeliczone, bo poprzednio docisk łożysk w gniazdach był liczony zbyt sztywno (podawane było 12,3 mm przy −400). Oba stany, z ładunkiem i bez, są powtarzalne i trzeba je skorygować w osi Z.

Szacowana częstotliwość drgań własnych: około 5 Hz przed krawędzią i 8 Hz przy drukarce. Program potrzebuje łagodnych ramp i krótkiego postoju przed chwytem.

Składowe: [wyniki/ugiecia.txt](wyniki/ugiecia.txt). Masy i momenty: [wyniki/masy.txt](wyniki/masy.txt). Kontrola wzorników i DXF: [wyniki/wzorniki_dxf.txt](wyniki/wzorniki_dxf.txt).

## Napędy

Wyciąganie 15 N daje na J1/J2 do 2,55 Nm, dostępne 3,9 Nm przy założonych 0,20 Nm silnika MK3.

## Stateczność stołu

Moment ustalający stołu z drukarkami względem przednich nóg: 295 Nm. Robot wysunięty do przodu daje około 101 Nm. Osoba siadająca na krawędzi (100 kg) dodaje 250 Nm i stół się przechyla, dlatego musi być przykręcony do ściany lub podłogi.

## Ograniczenia

- Liczone statycznie, bez zmęczenia, pełzania w wysokiej temperaturze i drgań.
- Śruby, kleje i łożyska dobrane, ale nie liczone MES.
- Przed budową projekt powinna sprawdzić osoba z uprawnieniami lub doświadczeniem.
