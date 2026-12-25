# Co zmierzyć i kolejność budowy

## Zmierzyć przed zamówieniem

| # | Co | Przyjęto | Gdzie zmienić |
|---|---|---|---|
| 1 | Masa płyt: MK4, X1, H2D | 0,24 / 0,26 / 0,44 kg bez zaczepu | `arkusz.part` |
| 2 | Wysokość arkusza MK4 nad blatem | 88 mm | `zloz.py`: STACJE |
| 3 | Miejsce na zaczep 1 mm nad pierwszymi 11 mm płyty; w X1 i H2D linię czyszczenia dyszy przesunąć na Y ≥ 14 | wolne po zmianie G-code | `zaczep.part` |
| 4 | Odległość nóg stołu od przedniej krawędzi | 250; pod blatem do 170 od krawędzi musi być wolno na szynę i koryto prowadnika | analiza stateczności, `zloz.py`: koryto |
| 5 | Prostoliniowość krawędzi blatu | do 1 mm na 2 m | podkładki pod szyny |
| 6 | Rozstaw śrub przekładni EG17-G5 | 31×31, niepotwierdzony | `rozstaw_srub` w `korpus_j1.part`, `plyta_silnika.part` |
| 7 | Nakrętka Tr12×3: korpus, kołnierz | Ø22, Ø38 | `oprawa_nakretki.part` |
| 8 | Moment silnika MK3 przy 300 obr./min | min. 0,20 Nm | przełożenie J1, J2 |
| 9 | Skład obu zestawów po MK3 | 5 silników NEMA17, 2 PINDA lub SuperPINDA, koło GT2 16 z | BOM |
| 10 | Profil 20×40: średnica rdzeni pod gwint M6, szerokość rowka | Ø5, 6,2 mm | `profil.part` |
| 11 | Najmniejszy otwór, który firma wytnie laserem w 5 mm | wszystkie z DXF, najmniejszy Ø2,5 | jeśli nie: wiercić według wzorników, strony z blachami |
| 12 | X1: światło otworu drzwi, próg, promień i wysokość drzwi, odległość płyty od lica | 300, R 360, 65 | `drukarka.part`, `zloz.py`: DRZWI |
| 13 | H2D: to samo oraz strona zawiasu X1 i H2D | 400, R 420, 70, oba zawiasy po lewej | `drukarka.part`, `zloz.py`: DRZWI |
| 14 | Wysokość stołu X1 i H2D w pozycji wymiany i miejsce nad płytą do głowicy | 128 i 142 od podstawy drukarki | `zloz.py`: STACJE |
| 15 | Siła oderwania i wyciągnięcia płyty na X1 i H2D | jak MK4: 18 N i 15 N | `testy.py` |
| 16 | Serwo: wymiary korpusu i orczyka | standard 40×20×38 | `serwo.part` |
| 17 | Ile stół MK4 wystaje przed obudowę w pozycji wymiany; 80 mm przyjęto do najdalej wysuniętego punktu | przód płyty 80 od krawędzi stołu | `zloz.py`: STACJE |
| 18 | Mikroprzełącznik KW12-3: rozstaw otworów i położenie rolki | 9,5 mm | `krancowka.part` |

## Kolejność

| Etap | Zakres | Warunek przejścia dalej |
|---|---|---|
| 1 | Pomiary z tabeli, poprawki modelu | testy w modelu nadal zaliczone |
| 2 | Zaczep na jednej płycie każdego typu | 50 oderwań bez odklejenia, wydruk bez kolizji z dyszą |
| 3 | Przegub J2 z napędem | luz do 0,1°, moment min. 3 Nm |
| 4 | Chwytak na stole, ręcznie przy jednej drukarce; ustawić śruby 15° i śrubę prostowania | 20 wymian bez błędu; luźny wydruk nie zsuwa się z płyty pochylonej 15° |
| 4a | Ucho na drzwiach X1 i H2D | 100 otwarć hakiem bez odklejenia |
| 5 | Szyny 1 m, baza, kolumna, ramię | ugięcie zgodne z zakładką „Ugięcie” ±30 %, obciążnik 1,5 kg na tacy |
| 5a | Nauczenie wysokości i poziomu na każdej stacji z pustą tacą, potem poprawka Z od ładunku | tył płyty nie dotyka stołu ani półki przy 1 kg |
| 6 | Szyny 5 m, cały stół | powtarzalność ±0,5 mm |

Instrukcja montażu krok po kroku jest w modelu 3D, zakładka „Build it”.

## Bezpieczeństwo

1. Stół przykręcony do ściany lub podłogi przed pierwszym ruchem. Bez tego osoba siadająca na krawędzi go przewróci ([obliczenie](analiza.md#stateczność-stołu)).
2. Dwa przyciski bezpieczeństwa odcinające napędy, oznaczona strefa 0,8 m przed stołem na całej długości.
3. Śruba Tr12×3 jest samohamowna z małym zapasem. Sprawdzić opadanie osi Z z ładunkiem po wyłączeniu zasilania. Jeśli opada: hamulec albo druga nakrętka.
4. Zasilacz 230 V w zamkniętej obudowie z uziemieniem.
5. Śruba prostowania, oś pochylenia, szczęki i drzwi drukarek to miejsca ściskania. Przy ręcznym ustawianiu zasilanie napędów wyłączone.
6. Wydruk, który sam odkleił się od płyty, może się zsunąć przy 15° (tarcie musi być większe niż 0,27). Pierwsze próby bez nadzoru wykluczone.
