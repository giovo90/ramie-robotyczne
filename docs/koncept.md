# Konstrukcja v6

Wymiary w mm. Oś X wzdłuż stołu (0 w środku), Y w głąb od przedniej krawędzi. Stół istnieje i nie jest modelowany.

![Robot](../cad/rysunki/podglad_robot.png)

| Zespół | Rozwiązanie |
|---|---|
| Szyny X | HGR15, 5 m nad blatem i 5 m pod nim, 30 od krawędzi. Odcinki 3000 + 2000, złącza przesunięte o 1 m |
| Baza | po dwie płyty 276×94×5 u góry i u dołu, 4 wózki HGH15CA, dwa drukowane siodła. Dolne siodło ustawia się w fasolkach blachy ±2,5: pion kolumny i odchyłka grubości blatu |
| Napęd X | pas HTD5M-15 pod przednią krawędzią blatu, na boku w ceowniku 20×10; NEMA23 z enkoderem, koło 20 z, dwie rolki |
| Kolumna | dwa profile 20×40, L = 1060, zamknięte w skrzynkę dwiema blachami 74×5 |
| Oś Z | szyna HGR15 1000, śruba Tr12×3, silnik MK3 |
| J1, J2 | silnik MK3, przekładnia planetarna 5:1, pas HTD3M 20/90, razem 22,5:1; łożyska 2 × 6806 |
| J3 | silnik MK3, GT2 16/80, 5:1; łożyska 2 × 6804 |
| Człony | dwa profile 20×40 obok siebie, 320 między osiami, drukowane końcówki skręcone na wylot 6 × M5 |
| Chwytak | dwie szczęki dolne i dwie górne z gumą; zaciskają dwie sprężyny, otwiera serwo. Posuw 252 na szynie MGN12, silnik MK3 z przekładnią 5:1 |
| Taca | dwa zęby z blachy 5 mm po bokach chwytaka, z hakami do drzwi |
| Płyta robocza | z przodu przyklejony zaczep ze stali sprężynowej 1 mm, 33×160 |

Kolumna jest z prawej, ramię z lewej (kąt J1 od 75 do 285°, 180° = wzdłuż stołu w lewo). Drzwi X1 i H2D mają zawias po lewej i otwierają się przed ramieniem, nie w stronę kolumny.

## Węzły obrotowe

- Dolna część to dwie połówki z gniazdami łożysk, ściśnięte śrubami: J1 6 × M6×120, J2 i J3 śrubami profili M5×100. Połówki zakłada się na gotowy wał z łożyskami.
- Wał z rury Ø32/20 (J3: Ø22/14) ma oba końce podtoczone na Ø30 h7 (Ø20 h7). Grubszy środek opiera się o bieżnie wewnętrzne obu łożysk, więc wał nie przesunie się w górę ani w dół.
- Dystans 5 mm stoi między bieżnią wewnętrzną a kołem zębatym. Luz osiowy kasują podkładki DIN 988.
- Koło zębate jest drukowane i przykręcone od spodu do górnej części węzła 4 × M4. Moment idzie przez śruby, nie przez wał.
- Rozstaw łożysk J1 zwiększony z 63 do 90 mm.

## Prostowanie tacy na ostatnich 16 mm

Policzka z krzywką nie ma. Chwytak wisi na osi Ø10 i opiera się o dwie śruby M6, które wyznaczają 15°. Na końcu cofania popychacz na wózku posuwu trafia w śrubę M6 w klocku na policzku i obraca chwytak do poziomu.

| Posuw | Pochylenie |
|---|---|
| 292 do 55,8 | 15° w dół |
| 55,8 do 40 | od 15° do 0° |
| 40 | 0°, pozycja przejazdu, przełącznik „taca w poziomie” |

Prostowanie z płytą H2D wymaga około 130 N. Napęd daje 180 N przy prądzie ograniczonym do 60 %. Ruch jest odwracalny.

![Chwytak](../cad/rysunki/podglad_chwytak.png)

## Czujniki położenia

| Co | Czujnik | Regulacja |
|---|---|---|
| J1, J2, J3 | mikroprzełącznik z rolką i krzywka na kole zębatym | fasolki ±4 i ±8 |
| Taca 0° i 15° | dwa takie same mikroprzełączniki | fasolki |
| Oś Z, oba końce | dwa mikroprzełączniki na kolumnie | przesuw w rowku profilu |
| Kolumna na X | PINDA z MK3 pod blatem i 11 flag: po jednej przy każdej stacji i jedna bazowa | śruba M6 w fladze, 1 obrót = 1 mm |
| Płyta w szczękach | druga PINDA | przesuw w obejmie |

Flaga ma na spodzie łeb śruby M6, więc czujnik widzi ten sam punkt przy każdym przejeździe i program może sprawdzić, czy enkoder X się nie rozjechał. Potrzebne są 2 sztuki PINDA. Jeśli zostały SuperPINDY, pasują tak samo.

## Przewody

Trzy prowadniki kablowe: X (wnętrze 15×30, R38, w korycie pod blatem), Z (ten sam typ, przy kolumnie) i posuw (10×10, R18). Wiązki do J1, J2, J3 i chwytaka są w modelu z pętlami na obrót, przewody chwytaka idą środkiem wału J3. Szafka z elektroniką jeździ z tyłu kolumny.

## Regulacja

| Co | Zakres |
|---|---|
| Kąt chwytania 15° | dwie śruby M6, 1 obrót = 1,1° |
| Poziom tacy | śruba prostowania M6, 1 obrót = 0,9° |
| Pion kolumny | fasolki ±2,5 w blasze |
| Prostopadłość płyt X do wózków | otwory Ø5 pod M4 |
| Naciąg pasów J1, J2, J3, posuwu, X | ±4, przesuw w rowku, przesuw w rowku, ±3, docisk w kotwie |
| Regały | 4 śruby poziomujące M6 i fasolki ±5 |
| Półki | fasolki ±4, ograniczniki ±4 |
| Czujniki | tabela wyżej |

## Wymiana płyty

1. Drukarka kończy wydruk i ustawia stół w pozycji wymiany.
2. X1 i H2D: hak tacy wchodzi od góry w ucho na szybie i ramię otwiera drzwi.
3. Szczęki pochylone 15° wchodzą na zaczep i zaciskają się.
4. Ramię podnosi przód, płyta obraca się wokół tylnej krawędzi i odrywa, aż dojdzie do 15°.
5. Ramię podnosi całą pochyloną płytę o 14 mm (H2D o 21 mm), żeby jej tył nie szurał o stół, gdy ramię się ugnie.
6. Szczęki ciągną płytę na tacę. Ostatnie 16 mm drogi prostuje ją do poziomu. Dopiero wtedy X rusza.
7. Na półce ta sama sekwencja w odwrotnej kolejności.

[Film](../cad/animacja/cykl.mp4) pokazuje pełny cykl X1 z drzwiami. Czasy ruchów są przyjęte.

## Rozmieszczenie na stole

Przód obudowy każdej drukarki stoi 80 mm od krawędzi stołu.

| Stacja | X | Przód płyty od krawędzi | Spód płyty nad blatem |
|---|---|---|---|
| MK4 nr 1 | −2330 | 80 (stół wysunięty) | 88 |
| MK4 nr 2 | −1780 | 80 (stół wysunięty) | 88 |
| Bambu X1 | −1230 | 145 | 128 |
| Bambu H2D | −680 | 150 | 142 |
| Regał MK4/X1, 7 poziomów co 26 | −200 | 80 | 75 |
| Regał H2D, 4 poziomy co 26 | 180 | 80 | 95 |
| Półki MK4/X1 | 555, 850, 1145 | 80 | 88 |
| Półka H2D | 1510 | 80 | 88 |

Podstawa 88 mm pod H2D nie jest już potrzebna. Regały i półki są drukowane w częściach i skręcane M5.

## Wysokość wydruku

Sprawdzone bryłą na całej płycie, przy przyjętych pozycjach stołu:

| Drukarka | Bez kolizji do |
|---|---|
| MK4, głowica podniesiona do 210 | 180 |
| X1 | 180 |
| H2D | 280, pełny cykl z półką sprawdzony do 200 |

## Blachy i profil

- Jedenaście kształtów z jednej blachy EN AW-6082-T6 5 mm. Tam, gdzie v5 miała 10 mm, pracują dwie takie same płyty jedna na drugiej.
- Wyjątek to zaczep płyty: 1.4310 1 mm. Musi wejść nad płytą pod dyszę, więc 5 mm nie wchodzi w grę.
- Jeden profil 20×40 z rowkiem 6, razem 4,05 m: 2 × 1060, 4 × 394, 1 × 352.

## Wydruki: 6 obrysów i 20 %

W najmocniej obciążonych miejscach są puste kanały Ø3: drukarka robi wokół każdego sześć obrysów, więc materiał jest tam pełny bez zmiany ustawień. Kanałów nie zaślepiać i nie usuwać. Położenie części na stole jest zapisane w plikach 3MF.

## Ruch ±400

Przy przejściu przez poziom blatu ramię musi być całe przed krawędzią. Dolny koniec kolumny jeździ na całej długości stołu, więc strefa przed stołem i pod nim musi być pusta.
