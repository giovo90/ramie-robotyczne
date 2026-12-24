# Plan budowy i testy (v2)

## Testy

| # | Test | Kryterium | Wynik |
|---|---|---|---|
| 1 | Uniesienie przodu arkusza o 8 mm | ≤ 30 N | **18 N**, spełnione |
| 2 | Wyciągnięcie arkusza z uniesionym przodem | ≤ 30 N | **15 N**, spełnione |
| 3 | Moment silnika MK3 przy 300 i 600 obr./min | ≥ 0,13 Nm | |
| 4 | Prostoliniowość krawędzi blatu i zmiana grubości na 5 m | ≤ 1 mm; więcej wymaga podkładek | |
| 5 | Ugięcie krawędzi blatu pod 10 kg w połowie między nogami | ≤ 0,5 mm | |

## Pomiary przed CAD

1. Blat: długość, głębokość, grubość, materiał, wysokość od podłogi, położenie nóg i belek.
2. Arkusz: szerokość, głębokość, grubość, **masa**, kształt przodu.
3. MK4: wysokość stołu nad blatem, wystawanie arkusza w Y210 przed drukarkę, prześwit przodu w Y−4.
4. Typowa największa wysokość wydruku.

## Etapy

| Etap | Zakres | Warunek przejścia dalej |
|---|---|---|
| 1 | Pozostałe testy i pomiary | kryteria powyżej |
| 2 | Prototyp przegubu J2 (40:1) | luz ≤ 0,1°, moment ≥ 6 Nm |
| 3 | CAD całości na zmierzonych wymiarach | brak kolizji w 3D |
| 4 | Odcinek szyny 1 m z zaciskiem C na docelowym blacie | ugięcie ≤ 1 mm przy 25 Nm |
| 5 | Kolumna Z i ramię na odcinku 1 m, jedna drukarka | 20 wymian bez błędu |
| 6 | Szyna 5 m, oś X | powtarzalność ±0,5 mm na narzędziu |
| 7 | 4 drukarki, kolejka w ESP32 | 10 cykli na drukarkę pod nadzorem |

Etap 5 sprawdza całą zasadę działania przed zakupem 10 m szyn.
