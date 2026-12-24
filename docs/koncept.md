# Konstrukcja v3

Wymiary w mm. Oś X wzdłuż stołu (0 w środku), Y w głąb od przedniej krawędzi, T to wysokość spodu arkusza.

![Robot](../cad/rysunki/podglad_robot.png)

| Zespół | Rozwiązanie |
|---|---|
| Szyny X | HGR15, 5 m nad blatem i 5 m pod nim, 30 od krawędzi. Odcinki 3000 + 2000, złącza przesunięte o 1 m |
| Baza | dwie płyty 6061 276×94×10, 4 wózki HGH15CA, dwa drukowane siodła. Dolne siodło ustawia się w rowkach kolumny, co kasuje odchyłkę grubości blatu |
| Napęd X | pas HTD5M-15 na blacie, NEMA23 z enkoderem na bazie, koło 20 z |
| Oś Z | kolumna 40×80, L = 1060, szyna HGR15 1000, śruba Tr12×3, silnik MK3 |
| J1, J2 | silnik MK3, przekładnia planetarna 5:1, pas HTD3M 20/90, razem 22,5:1; łożyska 2 × 6806 |
| J3 | silnik MK3, GT2 16/80, 5:1; łożyska 2 × 6804 |
| Człony | dwie rury 40×20×2 obok siebie, 320 między osiami, drukowane rdzenie skręcone na wylot 6 × M5 |
| Narzędzie | podajnik: taca z dwóch rur 20×10, zabierak na szynie MGN12, skok 252, silnik MK3, PINDA. Przyłącze ISO 9409-1-50-4-M6 |
| Arkusz | drukowana stopka z dwoma gniazdami Ø8,6, połączona z arkuszem stalową nakładką 1 mm na klej |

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
