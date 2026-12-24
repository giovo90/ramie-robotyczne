# Plan budowy i testy

## Testy przed CAD

Dwa pierwsze decydują o koncepcie. Stół zimny, silniki MK4 wyłączone, waga bagażowa.

| # | Test | Kryterium |
|---|---|---|
| 1 | Siła pionowa do uniesienia przodu arkusza o 8 mm | ≤ 30 N |
| 2 | Siła pozioma do wyciągnięcia arkusza z przodem uniesionym o 8 mm | ≤ 30 N |
| 3 | Moment silnika X z ramieniem 100 mm i wagą, prąd z Einsy | ≥ 0,20 Nm (≥ 2 N na 100 mm) |
| 4 | Opadanie śruby Z bez zasilania pod obciążeniem 1,7 kg na silnik | nie opada; inaczej przeciwwaga |
| 5 | Krótki plik G-code z ruchem Y wysłany przez PrusaLink po wydruku | rusza bez pytań i bazowania |

## Pomiary

1. Arkusz: szerokość, głębokość, grubość, masa, kształt przodu, wycięcie na kołki.
2. Wysokość stołu nad blatem.
3. Wystawanie stołu przed drukarkę w Y210 i prześwit przodu w Y−4.
4. Oś dyszy do najdalszego przodu głowicy.
5. Długości pasków X i Y, liczba i luz LM8UU.
6. Dostępne miejsce na blacie (potrzeba około 1,15 × 1,15 m).

## Etapy

| Etap | Zakres | Warunek przejścia dalej |
|---|---|---|
| 1 | Testy i pomiary | kryteria powyżej |
| 2 | Prototyp samego przegubu J2: koło 160T, pasek, 2 łożyska | luz ≤ 0,1°, moment ≥ 1,5 Nm |
| 3 | CAD całości na zmierzonych wymiarach | brak kolizji w 3D |
| 4 | Kolumna Z + Einsy z Marlinem | skok 180 mm, 3,4 kg bez gubienia kroków |
| 5 | J1–J3, ESP32, kinematyka, panel WWW | powtarzalność ±0,5 mm na nadgarstku |
| 6 | Narzędzie do arkuszy, stojaki | 20 wymian bez wydruku, potem 20 z wydrukiem |
| 7 | Integracja z PrusaLink | 10 cykli pod nadzorem |
| 8 | Chwytak uniwersalny | według zadania |
