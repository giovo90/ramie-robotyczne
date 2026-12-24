# Co zmierzyć i kolejność budowy

## Zmierzyć przed zamówieniem

| # | Co | Przyjęto | Gdzie zmienić |
|---|---|---|---|
| 1 | Masa i grubość arkusza | 0,39 kg, 0,5 mm | `arkusz.part` |
| 2 | Wysokość arkusza MK4 nad blatem | 88 mm | `zloz.py`: T_ST |
| 3 | Miejsce na nakładkę 1,5 mm nad pierwszymi 11 mm arkusza (linia czyszczenia dyszy) | wolne | `nakladka.part` |
| 4 | Nogi stołu: przekrój, położenie | 70×70, 250 od krawędzi, x = ±800, ±2400 | `wneka_nog` w `main.asm` |
| 5 | Prostoliniowość krawędzi blatu | do 1 mm na 2 m | podkładki pod szyny |
| 6 | Rozstaw śrub przekładni EG17-G5 | 31×31, niepotwierdzony | `rozstaw_srub` w `korpus_j1.part`, `plyta_silnika.part` |
| 7 | Nakrętka Tr12×3: korpus, kołnierz | Ø22, Ø38 | `oprawa_nakretki.part` |
| 8 | Moment silnika MK3 przy 300 obr./min | min. 0,20 Nm | przełożenie J1, J2 |
| 9 | Skład obu zestawów po MK3 | 6 silników, 2 PINDA, koła i paski GT2 | BOM |
| 10 | Profil 20×40: średnica rdzeni pod gwint M6, szerokość rowka | Ø5, 6,2 mm | `profil.part` |
| 11 | Najmniejszy otwór, który firma wytnie laserem w 5 i 10 mm | wszystkie z DXF | jeśli nie: wiercić według wzorników, strony 4 i 5 |

## Kolejność

| Etap | Zakres | Warunek przejścia dalej |
|---|---|---|
| 1 | Pomiary z tabeli, poprawki modelu | testy w modelu nadal zaliczone |
| 2 | Stopka z nakładką na jednym arkuszu | 50 uniesień 18 N bez odklejenia, wydruk bez kolizji z dyszą |
| 3 | Przegub J2 z napędem | luz do 0,1°, moment min. 3 Nm |
| 4 | Podajnik na stole, ręcznie przy jednej drukarce | 20 wymian bez błędu |
| 5 | Szyny 1 m, baza, kolumna, ramię | ugięcie zgodne z zakładką „Ugięcie” ±30 % |
| 6 | Szyny 5 m, cały stół | powtarzalność ±0,5 mm |

Instrukcja montażu krok po kroku jest w modelu 3D, zakładka „Build it”.

## Bezpieczeństwo

1. Stół przykręcony do ściany lub podłogi.
2. Dwa przyciski bezpieczeństwa odcinające napędy, oznaczona strefa 0,8 m przed stołem na całej długości.
3. Śruba Tr12×3 jest samohamowna z małym zapasem. Sprawdzić opadanie osi Z z ładunkiem po wyłączeniu zasilania. Jeśli opada: hamulec albo druga nakrętka.
4. Zasilacz 230 V w zamkniętej obudowie z uziemieniem.
