# Konstrukcja v4

Wymiary w mm. Oś X wzdłuż stołu (0 w środku), Y w głąb od przedniej krawędzi, T to wysokość spodu arkusza.

![Robot](../cad/rysunki/podglad_robot.png)

| Zespół | Rozwiązanie |
|---|---|
| Szyny X | HGR15, 5 m nad blatem i 5 m pod nim, 30 od krawędzi. Odcinki 3000 + 2000, złącza przesunięte o 1 m |
| Baza | dwie płyty 6061 276×94×10, 4 wózki HGH15CA, dwa drukowane siodła. Dolne siodło ustawia się w fasolkach tylnej blachy, co kasuje odchyłkę grubości blatu do ±2,5 |
| Napęd X | pas HTD5M-15 na blacie, NEMA23 z enkoderem na bazie, koło 20 z |
| Kolumna | dwa profile 20×40, L = 1060, zamknięte w skrzynkę dwiema blachami 74×5 z lasera; przednia ma gwinty M4 pod szynę Z |
| Oś Z | szyna HGR15 1000, śruba Tr12×3, silnik MK3 |
| J1, J2 | silnik MK3, przekładnia planetarna 5:1, pas HTD3M 20/90, razem 22,5:1; łożyska 2 × 6806 |
| J3 | silnik MK3, GT2 16/80, 5:1; łożyska 2 × 6804 |
| Człony | dwa profile 20×40 obok siebie, 320 między osiami, drukowane rdzenie skręcone na wylot 6 × M5. Płyty silników na nakrętkach w rowkach, pas napina się przesunięciem płyty |
| Narzędzie | podajnik: taca z dwóch zębów z blachy 5 mm, belka z profilu 20×40, zabierak na szynie MGN12, skok 252, silnik MK3, PINDA. Przyłącze ISO 9409-1-50-4-M6 |
| Arkusz | drukowana stopka z dwoma gniazdami Ø8,6, połączona z arkuszem stalową nakładką 1 mm na klej |

## Jeden profil aluminiowy

Wszędzie jest profil konstrukcyjny 20×40 z rowkiem 6 (A = 290 mm², I = 4,6 i 1,2 cm⁴, 0,78 kg/m).

| Długość | Sztuk | Gdzie | Obróbka |
|---|---|---|---|
| 1060 | 2 | kolumna | gwinty M6 w obu czołach |
| 394 | 4 | ramiona L1, L2 | 12 otworów Ø6 na wylot, według wzornika |
| 352 | 1 | belka podajnika | gwinty M6 w jednym czole |

## Wydruki: 6 obrysów i 20 %

Przy dyszy 0,4 mm sześć obrysów to około 2,7 mm pełnej ścianki. W najmocniej obciążonych miejscach są puste kanały Ø3: drukarka robi wokół każdego sześć obrysów, więc materiał jest tam pełny bez zmiany ustawień wydruku. Kanałów nie zaślepiać i nie usuwać. Końcówki ramienia drukuje się na boku, siodła na stojąco (położenie na stole jest zapisane w plikach 3MF).

## Dlaczego podajnik zamiast zatrzasku

Arkusz 0,5 mm trzymany tylko za przód z 1 kg wydruku ugiąłby się o około 27 mm. Taca podpiera go z obu stron, a ramię stoi w miejscu podczas wyciągania.

## Wymiana arkusza

1. Stół drukarki wysunięty, głowica min. 20 mm nad wydrukiem.
2. Baza staje 150 mm na lewo od środka drukarki, taca wysuwa się do przodu.
3. Kołki zabieraka wchodzą od dołu w stopkę. Z unosi przód arkusza o 12 mm (zmierzone 18 N).
4. Zabierak ściąga arkusz na tacę (zmierzone 15 N), taca cofa się znad sąsiednich stopek.
5. Baza jedzie do półki, zabierak wsuwa arkusz, Z opuszcza go i zwalnia kołki.
6. Robot bierze czysty arkusz z regału i zakłada go tak samo.

Regał opróżnia się od najniższego poziomu. Pełny cykl w animacji trwa 55 s, czasy ruchów są przyjęte.

## Rozmieszczenie na stole

| Stacja | X |
|---|---|
| Drukarki, środek | −1950, −1400, −850, −300 |
| Regał czystych arkuszy, 8 poziomów co 25 | 700 |
| Półki na wydruki | 1150, 1450, 1750, 2050 |

Przód każdego arkusza leży 345 od krawędzi blatu, spód 88 nad blatem.

## Ruch ±400

Kolumna stoi przed krawędzią, więc wózek Z mija blat swobodnie. Przy przejściu przez poziom blatu ramię musi być całe przed krawędzią. Dolny koniec kolumny jest 334 nad podłogą i jeździ na całej długości stołu, więc ta strefa musi być pusta.
