# Części (v2)

Użytkownik ma dwa zestawy po konwersji MK3 → MK4. Skład wg [mk4-print-remover](https://github.com/giovo90/mk4-print-remover/blob/main/docs/czesci.md), do sprawdzenia.

## Z odzysku

| Część | Jest (2 zestawy) | Potrzeba | Użycie |
|---|---|---|---|
| Silniki X, Y, E | 6 | 4 | Z, J1, J2, J3 |
| Einsy RAMBo | 2 | 1 | sterowanie; druga na zapas |
| Koła GT2 16T | 4 * | 5 | 2× J1, 2× J2, 1× J3 |
| Paski GT2 X, Y | 4 * | 3 odcinki | ostatnie stopnie J1, J2, J3 |
| PINDA / SuperPINDA | 2 * | 1 | wykrycie arkusza |

\* z wiedzy o MK3, niepotwierdzone.

**Nieużyte w v2:** silniki Z ze śrubą 320 mm, pręty 8×320, LM8UU. Są za krótkie na ruch ±400 mm.

## Do kupienia

| Część | Ilość | Uwagi |
|---|---|---|
| Szyna HGR15 | 2 × 5 m | maks. długość odcinka 4 m, więc każda z 2 części; złącza w różnych miejscach, końce szlifowane do łączenia |
| Wózek HGH15CA | 4 | napięcie wstępne lekkie |
| Szyna HGR15 1000 mm + 2 wózki | 1 kpl. | oś Z |
| Profil alu 40×80, 1000 mm | 1 | kolumna |
| Śruba Tr12×3, 1000 mm, nakrętka, 2 podpory | 1 kpl. | oś Z |
| Silnik NEMA23 z enkoderem i sterownikiem | 1 | min. 1 Nm; utrata kroków na X grozi uderzeniem w drukarkę |
| Pas HTD5M 15 mm z linką stalową | około 5,5 m | + koło 20T, 2 rolki |
| Rura alu 40×40×2 | około 0,7 m | człony |
| Paski zamknięte GT2, koła 64T | 2 kpl. | pierwszy stopień J1, J2 |
| Koło GT2 16T, otwór 5 mm | 1–2 | ponad stan z odzysku |
| Łożysko 6806-2RS / 6804-2RS | 4 / 2 | J1, J2 / J3 |
| Zasilacz | 1 | 24 V, min. 10 A; zakres dobrać do sterownika X |
| ESP32-S3-DevKitC-1, konwerter poziomów, przetwornica 5 V 3 A | po 1 | |
| Serwo z metalową przekładnią, klasa 20 kg·cm | 1 | zatrzask |
| Krańcówki | 6 | X (2), Z, J1, J2, J3 |
| Wyłączniki awaryjne NC | 2 | oba końce szyny |
| Prowadnik kablowy | około 2,7 m | zasilanie ze środka szyny |
| Arkusze stalowe | min. 5, zalecane 8 | są 3; po jednym na drukarkę + zapas czystych |
| Śruby, wkładki M3, przewody | kpl. | |

## Do wydruku

PETG, ścianki min. 4 obrysy: zacisk C (2 połówki, wzmocnione płaskownikiem lub blachą), wózek Z, konsola J1, głowice członów (4), koła 160T (2) i 80T (1), mocowania silników (5), narzędzie, stopki arkuszy (po 1 na arkusz), miejsca odkładcze (4), stojak czystych arkuszy. Szacunek: 35–40 części, 3–4 kg filamentu.
