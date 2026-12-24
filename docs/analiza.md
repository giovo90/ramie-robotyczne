# Analiza v5

## Kolizje

Siatki 3D wszystkich części wzdłuż tych samych torów, które pokazuje film: pełna wymiana dla każdej z czterech drukarek razem z otwieraniem i zamykaniem drzwi X1 i H2D, ruch ±400 mm z płytą H2D w trzech miejscach szyny, zasięg 600 i 200. Wydruk jako bryła na całej płycie: 190 mm na MK4 i X1, 200 mm na H2D. Wynik: 0 kolizji ([log](wyniki/kolizje.txt)). Granice wysokości wydruku: [log](wyniki/wysokosc.txt).

Wymiary wnętrza X1 i H2D oraz tor drzwi są przyjęte, więc po pomiarach sprawdzenie trzeba powtórzyć. Osie poruszane niezależnie mogą się zderzyć: program sterujący musi trzymać się tych torów albo mieć strefy zakazane.

## Wytrzymałość

Solver w artefakcie, wymagany współczynnik 2, wydruki 6 obrysów i 20 %. Obciążenia zmienia się suwakiem na karcie testu. Ładunek obliczeniowy: 1 kg wydruku i płyta H2D, razem 1,48 kg.

| Część | Materiał | v4 | v5 |
|---|---|---|---|
| Nasada ramienia | PETG | 4,2 | 3,4 |
| Korpus J1 | PETG | 2,4 | 2,1 |
| Siodło kolumny | PETG | 2,5 | 2,9 |
| Końcówka ramienia, przejazd | PETG | 2,6 | 2,2 |
| Końcówka ramienia, odrywanie płyty | PETG | – | 2,4 |
| Korpus chwytaka | PETG | 2,9 | 3,7 |
| Kołnierz J3 | PETG | 2,3 | 2,6 |
| Oprawa nakrętki Z | PETG | 2,2 | 2,2 |
| Kotwa pasa, najazd 23 kg przy 0,5 m/s | PETG | 2,6 | 2,8 |
| Szczęka dolna | PETG | – | 2,5 |
| Widły pochylenia | PETG | – | 5,1 |
| Wspornik rolki krzywki | PETG | – | 6,9 |
| Oprawka osi szczęki | PETG | – | 12 |
| Ucho na drzwi | PETG | – | 4,8 |
| Płyta wózków X | 6061-T6 | 6,0 | 4,6 |
| Blacha kolumny pod szyną Z | 6061-T6 | 8,5 | 7,5 |
| Płyta silnika X | 6061-T6 | – | 6,4 |
| Policzek z krzywką, rolka 79 N | 6061-T6 | – | 15,6 |
| Oparcie 15° | 6061-T6 | – | 2,7 |
| Nośnik szczęk | 6061-T6 | – | 7,5 |
| Szczęka górna zamknięta / otwierana serwem | 6061-T6 | – | 22,7 / 3,0 |
| Ząb tacy, płyta / hak na drzwiach | 6061-T6 | 69 | 41 / 13,6 |
| Zaczep płyty | 1.4310 | – | 7,6 |
| Profil ramienia 20×40 | 6063-T66 | 6,5 | 5,7 (oszacowanie, siatka zgrubna) |
| Blat | sklejka | 20, 0,96 mm | 21, 0,87 mm |

Dla wydruków współczynniki dotyczą typowej jakości. Przy złym spajaniu warstw poniżej zakładanego obciążenia pękają: oprawa nakrętki Z (0,67), końcówka przy odrywaniu (0,83), szczęka dolna (0,89), kołnierz J3 (0,92), korpus J1 (0,96) i końcówka w przejeździe (0,98). Te części trzeba drukować z suchego filamentu i obciążyć próbnie przed montażem.

Blacha 5754-H22 zamiast 6061-T6 ma granicę plastyczności 130 zamiast 276 MPa. Oparcie 15° i szczęka górna wtedy nie spełniają współczynnika 2 (1,3 i 1,4), więc policzki i szczękę górną zamawiać tylko z 6082-T6 lub 6061-T6.

Drugi, niezależny solver (`mes.py`, gmsh + scikit-fem) policzył podatność 10 części. Do ugięcia całego robota przyjęto z niego sztywności z mnożnikiem 2,5 na pełzanie wydruków.

## Masy

| | v4 | v5 |
|---|---|---|
| Całość jeżdżąca po szynie X | 22,4 kg | 23,2 kg |
| Zespół osi Z z ramieniem | 8,3 kg | 8,9 kg |
| Ramię od J1 | 5,65 kg | 6,25 kg |
| Chwytak od J3 | 1,8 kg | 2,4 kg |
| Największy ładunek (H2D, wydruk 1 kg, zaczep) | 1,39 kg | 1,48 kg |
| Moment gnący w J1 z ładunkiem | 34,4 Nm | 39,8 Nm |
| Wydruki razem | 7,8 kg | 7,6 kg |

## Ugięcie na środku płyty H2D przy 1,48 kg

| Położenie | v4 | v5 | v5, tylko od ładunku |
|---|---|---|---|
| Przy drukarce | 7,5 mm | 17,0 mm | 9,2 mm |
| Przed krawędzią, +400 | 20,4 mm | 28,3 mm | 11,9 mm |
| Przed krawędzią, −400 | 20,7 mm | 28,7 mm | 12,0 mm |
| 600 w głąb | 16,0 mm | 24,1 mm | 11,3 mm |

Wzrost pochodzi z cięższego chwytaka, dłuższej płyty H2D i dodatkowego przegubu pochylenia. Podatność korpusu chwytaka jest policzona tak, jakby cały moment przenosiło samo ucho osi, więc wynik jest ostrożny. Oba stany, z ładunkiem i bez, są powtarzalne i trzeba je skorygować w osi Z.

Szacowana częstotliwość drgań własnych: około 4 Hz przed krawędzią i 5 Hz przy drukarce. Program potrzebuje łagodnych ramp i krótkiego postoju przed chwytem.

Składowe: [wyniki/ugiecia.txt](wyniki/ugiecia.txt). Masy i momenty: [wyniki/masy.txt](wyniki/masy.txt). Kontrola wzorników i DXF: [wyniki/wzorniki_dxf.txt](wyniki/wzorniki_dxf.txt).

## Chwyt i pochylenie

| | Wartość |
|---|---|
| Docisk szczęk | około 60 N, 2 sprężyny po około 55 N na dźwigni |
| Siła posuwu na krzywce | do 28 N, napęd daje około 78 N |
| Moment pochylenia, szczęki wysunięte / na tacy | 9,8 / 5,7 Nm |
| Tarcie potrzebne, żeby luźny wydruk nie zsunął się przy 15° | 0,27 |

Szczęki trzymają bez zasilania. Tarcie luźnego wydruku o PEI nie zostało zmierzone i wymaga próby.

## Stateczność stołu

Moment ustalający względem przednich nóg: około 415 Nm (blat 200, H2D 118, X1 55, dwie MK4 43). Robot wysunięty do przodu z ładunkiem daje około 95 Nm. Osoba siadająca na krawędzi (100 kg) dodaje 245 Nm, więc zapas spada do 1,2. Stół ma być przykręcony do ściany lub podłogi.

## Ograniczenia

- Liczone statycznie, bez zmęczenia, pełzania w wysokiej temperaturze i drgań.
- Siły odrywania i wyciągania płyt X1 i H2D przyjęte jak dla MK4.
- Śruby, kleje i łożyska dobrane, ale nie liczone MES. Klejenie zaczepu i uch wymaga prób.
- Przed budową projekt powinna sprawdzić osoba z uprawnieniami lub doświadczeniem.
