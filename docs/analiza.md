# Analiza v6

## Kolizje

Siatki 3D wszystkich części wzdłuż tych samych torów, które pokazuje film: pełna wymiana dla każdej z czterech drukarek razem z drzwiami X1 i H2D, regał, półki, ruch ±400 mm z płytą H2D w trzech miejscach szyny, zasięg 600 i 200. Wydruk jako bryła na całej płycie: 180 mm na MK4 i X1, 200 mm na H2D. Razem 15 przebiegów.

| Stan robota | Wynik |
|---|---|
| Bez ugięcia | 0 kolizji ([log](wyniki/kolizje.txt)) |
| Ugięty, wysokości nauczone na stacjach, poprawka Z od ładunku | 0 kolizji ([log](wyniki/kolizje_ugiecie_regulacja.txt)) |
| Ugięty, bez żadnej regulacji | są kolizje ([log](wyniki/kolizje_ugiecie_bez_regulacji.txt)): tył płyty zahacza o stół i półkę, uchwyt prowadnika posuwu o szynę, hak o ucho drzwi |

Stan ugięty: ciężar własny z pełzaniem wydruków, ładunek 1,48 kg × 1,25 i siła odrywania 18 N × 1,25 na szczękach. Śruby 15° i prostowania ustawione przy pustej tacy. Poprawka Z odpowiada ładunkowi 0,9 kg, więc próba obejmuje też niedokładną poprawkę. Przejazdy ±400 i zasięg są wolne od kolizji także bez regulacji.

Wymiary wnętrza X1 i H2D oraz tor drzwi są przyjęte, więc po pomiarach sprawdzenie trzeba powtórzyć. Osie poruszane niezależnie mogą się zderzyć: program sterujący musi trzymać się tych torów albo mieć strefy zakazane.

## Ugięcie na środku płyty H2D przy 1,48 kg

Dwie niezależne metody: rama 3D z podatnymi węzłami i obciążenia jednostkowe.

| Położenie | v5 | Rama 3D | Obc. jednostkowe | w tym ciężar własny | w tym ładunek |
|---|---|---|---|---|---|
| Przy drukarce H2D | 17,0 | 18,0 | 15,9 | 10,2–11,9 | 5,7–6,0 |
| Przejazd | – | 15,9 | 14,7 | 9,6–10,5 | 5,1–5,4 |
| Przed krawędzią, +400 | 28,3 | 21,4 | 21,4 | 14,8 | 6,6 |
| Przed krawędzią, −400 | 28,7 | 21,4 | 21,5 | 14,9 | 6,6 |
| 600 w głąb | 24,1 | 20,1 | 21,4 | 13,9–14,6 | 6,2–6,8 |

Wartości w mm. Płyta pochyla się przy tym o 1,6 do 2,2°.

Przed zwiększeniem rozstawu łożysk J1 wychodziło do 27 mm. Najwięcej dają teraz węzeł J1 z wózkiem Z (4 do 9 mm) i chwytak z J3 (4,4 mm). Ciężar własny jest stały i znika po nauczeniu wysokości na maszynie. Do skorygowania w programie zostaje 5 do 7 mm od ładunku.

Błędy znalezione w obliczeniach v5:

- mnożnik pełzania 2,5 zastosowany także do krótkotrwałego ładunku (część „od ładunku” 9 do 12 mm była zawyżona),
- pominięta podatność mechanizmu trzymającego kąt tacy,
- zakładka „Ugięcie” przesuwała zespoły schodkowo bez obrotu.

Drugi, niezależny solver (`mes.py`, gmsh + scikit-fem) policzył podatność części. Dla ciężaru własnego przyjęto mnożnik 2,5 na pełzanie wydruków. Program potrzebuje łagodnych ramp i krótkiego postoju przed chwytem.

Składowe: [ugiecia.txt](wyniki/ugiecia.txt), [ugiecia_rama3d.txt](wyniki/ugiecia_rama3d.txt), podatności części: [mes.txt](wyniki/mes.txt).

## Wytrzymałość

Szacunek z solvera w artefakcie, wymagany współczynnik 2, wydruki 6 obrysów i 20 %. Obciążenia zmienia się suwakiem na karcie testu. Ładunek obliczeniowy: 1 kg wydruku i płyta H2D, razem 1,48 kg.

| Część | Materiał | v5 | v6 |
|---|---|---|---|
| Nasada L1 | PETG | 3,4 | 2,9 |
| Korpus J1, tylna / przednia połówka | PETG | 2,1 | 2,9 / 2,4 |
| Siodło kolumny | PETG | 2,9 | 2,1 |
| Końcówka L1: wyprostowane / L2 w bok | PETG | 2,2 | 3,4 / 3,1 |
| Koło zębate J1, pełny moment silnika | PETG | – | 2,4 |
| Korpus chwytaka: przejazd / na śrubach 15° | PETG | 3,7 | 2,7 / 2,4 |
| Kołnierz J3 | PETG | 2,6 | 2,4 |
| Widły pochylenia | PETG | 5,1 | 2,8 |
| Klocek śruby prostowania, posuw zablokowany | PETG | – | 9,2 |
| Popychacz, posuw zablokowany | PETG | – | 2,7 |
| Oprawa nakrętki Z | PETG | 2,2 | 3,8 |
| Kotwa pasa, najazd 27 kg przy 0,5 m/s | PETG | 2,8 | 2,2 |
| Szczęka dolna | PETG | 2,5 | 2,7 |
| Oprawka osi szczęki | PETG | 12 | 12 |
| Ucho na drzwi | PETG | 4,8 | 4,3 |
| Półka odkładcza, 5 kg | PETG | – | 12 |
| Płyta wózków X, 2 × 5 mm | 6082-T6 | 4,6 | 2,3 |
| Blacha kolumny pod szyną Z | 6082-T6 | 7,5 | 5,9 |
| Płyta silnika X | 6082-T6 | 6,4 | 3,6 |
| Policzek, posuw zablokowany na śrubie | 6082-T6 | – | 5,0 |
| Nośnik szczęk | 6082-T6 | 7,5 | 2,4 |
| Szczęka górna zamknięta / otwierana serwem | 6082-T6 | 22,7 / 3,0 | 21 / 2,8 |
| Ząb tacy, płyta / hak na drzwiach | 6082-T6 | 41 / 13,6 | 37 / 12 |
| Zaczep płyty | 1.4310 | 7,6 | 7,6 |
| Profil ramienia 20×40 | 6063-T66 | 5,7 | 4,9 (oszacowanie, siatka zgrubna) |

Dla wydruków współczynniki dotyczą typowej jakości. Przy złym spajaniu warstw poniżej zakładanego obciążenia pękają: kotwa pasa (0,83), koło zębate J1 (0,87), korpus chwytaka (0,93). Te części trzeba drukować z suchego filamentu i obciążyć próbnie przed montażem.

Policzki, nośnik i szczękę górną zamawiać tylko z 6082-T6 lub 6061-T6. Blacha 5754-H22 ma około połowę ich granicy plastyczności.

## Masy

| | v5 | v6 |
|---|---|---|
| Całość jeżdżąca po szynie X | 23,2 kg | 26,3 kg |
| Zespół osi Z z ramieniem | 8,9 kg | 11,0 kg |
| Ramię od J1 | 6,25 kg | 7,6 kg |
| Chwytak od J3 | 2,4 kg | 3,2 kg |
| Największy ładunek (H2D, wydruk 1 kg, zaczep) | 1,48 kg | 1,48 kg |
| Moment gnący w J1 z ładunkiem | 39,8 Nm | 46,4 Nm |
| Moment gnący w J2 z ładunkiem | – | 22,8 Nm |
| Wydruki razem, z regałami i półkami | 7,6 kg (bez nich) | 22,7 kg |

v6 liczy też łączniki, przewody i prowadniki, których v5 nie miała. Szczegóły: [masy.txt](wyniki/masy.txt).

## Chwyt i prostowanie

| | Wartość |
|---|---|
| Docisk szczęk | około 60 N, 2 sprężyny po około 55 N na dźwigni |
| Siła posuwu przy prostowaniu z płytą H2D | około 130 N, napęd daje 180 N przy 60 % prądu |
| Moment pochylenia, szczęki wysunięte / na tacy | 10,0 / 5,8 Nm |
| Tarcie potrzebne, żeby luźny wydruk nie zsunął się przy 15° | 0,27 |

Szczęki trzymają bez zasilania. Tarcie luźnego wydruku o PEI nie zostało zmierzone i wymaga próby.

## Stateczność stołu

Liczona względem przednich nóg, przyjęte 250 mm od krawędzi. Masy X1 i H2D 14 i 31 kg.

| Moment | Nm |
|---|---|
| Ustalający: blat 190, H2D 26, dwie MK4 12, X1 3 | około 230 |
| Wywracający: robot 27,7 kg najdalej przed stołem | około 130 |
| Osoba 100 kg siadająca na krawędzi | dodatkowo 245 |

Sam robot stołu nie przewraca (zapas 1,8), ale z osobą na krawędzi stół się przewróci. W v5 drukarki stały głębiej i zapas był większy. **Stół musi być przykręcony do ściany lub podłogi.**

## Wzorniki i DXF

Położenia otworów odczytane z gotowego PDF i kontury z DXF zgadzają się z modelem: [wzorniki_dxf.txt](wyniki/wzorniki_dxf.txt). Granice wysokości wydruku: [wysokosc.txt](wyniki/wysokosc.txt).

## Ograniczenia

- Liczone statycznie, bez zmęczenia, pełzania w wysokiej temperaturze i drgań.
- Siły odrywania i wyciągania płyt X1 i H2D przyjęte jak dla MK4.
- Śruby, kleje i łożyska dobrane, ale nie liczone MES. Klejenie zaczepu i uch wymaga prób.
- Przed budową projekt powinna sprawdzić osoba z uprawnieniami lub doświadczeniem.
