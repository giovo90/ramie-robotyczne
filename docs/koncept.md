# Konstrukcja v5

Wymiary w mm. Oś X wzdłuż stołu (0 w środku), Y w głąb od przedniej krawędzi.

![Robot](../cad/rysunki/podglad_robot.png)

| Zespół | Rozwiązanie |
|---|---|
| Szyny X | HGR15, 5 m nad blatem i 5 m pod nim, 30 od krawędzi. Odcinki 3000 + 2000, złącza przesunięte o 1 m |
| Baza | dwie płyty 6061 276×94×10, 4 wózki HGH15CA, dwa drukowane siodła. Dolne siodło ustawia się w fasolkach tylnej blachy, co kasuje odchyłkę grubości blatu do ±2,5 |
| Napęd X | pas HTD5M-15 pod przednią krawędzią blatu, na boku w ceowniku 20×10; NEMA23 z enkoderem na dolnej płycie wózków, koło 20 z, dwie rolki |
| Kolumna | dwa profile 20×40, L = 1060, zamknięte w skrzynkę dwiema blachami 74×5 z lasera; przednia ma gwinty M4 pod szynę Z |
| Oś Z | szyna HGR15 1000, śruba Tr12×3, silnik MK3 |
| J1, J2 | silnik MK3, przekładnia planetarna 5:1, pas HTD3M 20/90, razem 22,5:1; łożyska 2 × 6806 |
| J3 | silnik MK3, GT2 16/80, 5:1; łożyska 2 × 6804 |
| Człony | dwa profile 20×40 obok siebie, 320 między osiami, drukowane rdzenie skręcone na wylot 6 × M5 |
| Chwytak | dwie szczęki dolne i dwie górne z gumą 19×24×2; zaciskają dwie sprężyny, otwiera serwo. Posuw 252 na szynie MGN12, silnik MK3, PINDA. Przyłącze ISO 9409-1-50-4-M6 |
| Taca | dwa zęby z blachy 5 mm po bokach chwytaka, z hakami do drzwi |
| Płyta robocza | z przodu przyklejony zaczep ze stali sprężynowej 1 mm, 33×160; szczęki łapią 22 mm przed płytą |

## Pochylenie 15° bez silnika

Cały chwytak wisi na osi Ø10 w widłach pod kołnierzem J3. W lewym policzku wideł wycięta jest krzywka, po której toczy się rolka (łożysko 625) na wózku posuwu. Kąt zależy tylko od wysunięcia szczęk:

| Posuw | Pochylenie |
|---|---|
| 160 do 292 | 15° w dół, chwytak leży na oparciach obu policzków |
| 160 → 46 | rolka na krzywce podnosi tacę, kąt maleje płynnie do 0° |
| 46 do 40 | 0°, pozycja przejazdu |

![Chwytak](../cad/rysunki/podglad_chwytak.png)

Krzywka zwiększa siłę posuwu najwyżej do 28 N, napęd daje około 78 N. Ruch jest odwracalny, więc odkładanie idzie tą samą drogą.

## Dlaczego została taca

Sama płyta trzymana za przód ugięłaby się pod 1 kg o 35 do 70 mm. Szczęki chwytają i ciągną, taca niesie.

## Wymiana płyty

1. Drukarka kończy wydruk i ustawia stół w pozycji wymiany.
2. X1 i H2D: hak tacy wchodzi od góry w ucho na szybie i ramię otwiera drzwi w dwóch chwytach.
3. Szczęki wysuwają się pochylone 15°, wchodzą na zaczep i zaciskają się.
4. Oś Z podnosi przód o około 68 mm, a baza dosuwa się tak, żeby płyta obracała się wokół tylnej krawędzi. Płyta odrywa się od przodu, aż dojdzie do 15°.
5. Szczęki ciągną pochyloną płytę na tacę.
6. Na ostatnich 114 mm drogi krzywka prostuje chwytak do poziomu. Dopiero wtedy X rusza.
7. Na półce ta sama sekwencja w odwrotnej kolejności. Czysta płyta z regału wychodzi już pochylona, bo rowki mają spadek 15°.

Film pokazuje pełny cykl X1 z drzwiami. Czasy ruchów są przyjęte.

## Rozmieszczenie na stole

| Stacja | X | Przód płyty od krawędzi | Spód płyty nad blatem |
|---|---|---|---|
| MK4 nr 1 | −1980 | 345 | 88 |
| MK4 nr 2 | −1430 | 345 | 88 |
| Bambu X1 | −880 | 520 | 118 |
| Bambu H2D, na podstawie 88 | −330 | 450 | 216 |
| Regał MK4/X1, 7 poziomów co 26 | 150 | 345 | 75 |
| Regał H2D, 4 poziomy co 26 | 530 | 345 | 95 |
| Półki MK4/X1 | 905, 1200, 1495 | 345 | 88 |
| Półka H2D | 1860 | 345 | 88 |

H2D stoi na podstawie, bo dół otwartych drzwi musi minąć górne siodło kolumny.

## Wysokość wydruku

Sprawdzone bryłą na całej płycie, przy przyjętych pozycjach stołu:

| Drukarka | Wyjście z drukarki | Cały cykl sprawdzony do |
|---|---|---|
| MK4 | 190, głowica podniesiona do 210 | 190 |
| X1 | 190 | 190 |
| H2D | 320 | 200 |

Węższy wydruk może być wyższy, ale wymaga osobnego sprawdzenia.

## Jeden profil aluminiowy

Wszędzie jest profil konstrukcyjny 20×40 z rowkiem 6 (A = 290 mm², I = 4,6 i 1,2 cm⁴, 0,78 kg/m).

| Długość | Sztuk | Gdzie | Obróbka |
|---|---|---|---|
| 1060 | 2 | kolumna | gwinty M6 w obu czołach |
| 394 | 4 | ramiona L1, L2 | 12 otworów Ø6 na wylot, według wzornika |
| 352 | 1 | belka chwytaka | gwinty M6 w jednym czole |

## Wydruki: 6 obrysów i 20 %

Przy dyszy 0,4 mm sześć obrysów to około 2,7 mm pełnej ścianki. W najmocniej obciążonych miejscach są puste kanały Ø3: drukarka robi wokół każdego sześć obrysów, więc materiał jest tam pełny bez zmiany ustawień wydruku. Kanałów nie zaślepiać i nie usuwać. Położenie części na stole jest zapisane w plikach 3MF.

## Ruch ±400

Kolumna stoi przed krawędzią, więc wózek Z mija blat swobodnie. Przy przejściu przez poziom blatu ramię musi być całe przed krawędzią. Dolny koniec kolumny jest 334 nad podłogą i jeździ na całej długości stołu, więc ta strefa musi być pusta.
