# Analiza

## Kolizje

Siatki 3D wszystkich części, 13 przejazdów po 160–196 położeń i 2 pozycje skrajne, z bryłą wydruku 240×230×200 tam, gdzie wydruk jest na tacy. Wynik: 0 kolizji ([log](wyniki/kolizje.txt)). Sprawdzone: drukarki 1–4 → półki, regał → drukarki 1–4, ±400 mm w trzech miejscach szyny, zasięg 600 i 200.

Osie poruszane niezależnie mogą się zderzyć. Program sterujący musi trzymać się tych trajektorii albo mieć strefy zakazane.

## Wytrzymałość

Solver w artefakcie, wymagany współczynnik 2. Obciążenia zmienia się suwakiem na karcie każdego testu.

| Część | Materiał | Współczynnik |
|---|---|---|
| Nasada ramienia | PETG | 6,9 |
| Korpus J1 | PETG | 2,9 |
| Siodło kolumny | PETG | 3,7 |
| Płyta wózków X | 6061-T6 | 6,2 |
| Kolumna 40×80 | 6063-T5 | 4,4 (oszacowanie, siatka zgrubna) |
| Rura ramienia | 6060-T6 | 7,9 |
| Końcówka ramienia | PETG | 2,5 |
| Korpus podajnika | PETG | 2,4 |
| Zabierak | PETG | 46 |
| Nakładka stopki | 1.4310 | 5,8 |
| Kołnierz J3 | PETG | 4,3 |
| Wspornik silnika X | PETG | 3,1 |
| Oprawa nakrętki Z | PETG | 3,1 |
| Kotwa pasa, najazd 23 kg przy 0,5 m/s | PETG | 2,4 |
| Blat | sklejka | 20, ugięcie 0,96 mm |

Dla wydruków współczynniki dotyczą typowej jakości. Przy złym spajaniu warstw kotwa pęka przy 0,91 zakładanego uderzenia.

Drugi, niezależny solver (`mes.py`, gmsh + scikit-fem) policzył 8 części: naprężenia tego samego rzędu, przemieszczenia wydruków 2–3 razy mniejsze. Do ugięcia całego robota przyjęto wariant ostrożny, z mnożnikiem 2,5.

## Ugięcie końcówki przy 1,39 kg

| Położenie | Razem | Od ładunku |
|---|---|---|
| Przy drukarce | 4,6 mm | 2,4 mm |
| Przed krawędzią, +400 | 11,6 mm | 4,4 mm |
| Przed krawędzią, −400 | 12,3 mm | 4,6 mm |
| 600 w głąb | 9,1 mm | 4,0 mm |

Część stała ugięcia jest powtarzalna i koryguje się ją w osi Z. Składowe: [wyniki/ugiecia.txt](wyniki/ugiecia.txt). Masy i momenty: [wyniki/masy.txt](wyniki/masy.txt).

## Napędy

Wyciąganie 15 N daje na J1/J2 do 2,55 Nm, dostępne 3,9 Nm przy założonych 0,20 Nm silnika MK3.

## Stateczność stołu

Moment ustalający stołu z drukarkami względem przednich nóg: 295 Nm. Robot wysunięty do przodu daje 99 Nm. Osoba siadająca na krawędzi (100 kg) dodaje 250 Nm i stół się przechyla, dlatego musi być przykręcony do ściany lub podłogi.

## Ograniczenia

- Liczone statycznie, bez zmęczenia, pełzania w wysokiej temperaturze i drgań.
- Śruby, kleje i łożyska dobrane, ale nie liczone MES.
- Przed budową projekt powinna sprawdzić osoba z uprawnieniami lub doświadczeniem.
