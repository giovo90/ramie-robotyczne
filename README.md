# ramie-robotyczne

Ramię robotyczne na szynie 5 m, które obsługuje cztery drukarki Prusa MK4: zdejmuje arkusz z wydrukiem, odkłada go na końcu stołu i zakłada czysty. Z wymiennym narzędziem nadaje się też do innych zadań.

**Status:** koncept v2 z obliczeniami. Nie ma jeszcze CAD ani firmware, nic nie zostało zbudowane.

| | |
|---|---|
| Kinematyka | 5 osi: szyna X + Z + SCARA (J1, J2, J3) + wymienne narzędzie |
| Zasięg | 600 mm w głąb stołu, 200 mm do tyłu, liczone od krawędzi blatu |
| Ruch pionowy narzędzia | ±400 mm względem prowadnic |
| Ładunek | wydruk 1 kg + arkusz (0,39 kg w obliczeniach) |
| Prowadnice | HGR15 na blacie i pod blatem |
| Sterowanie | ESP32-S3 + Einsy RAMBo; Raspberry Pi niepotrzebne |

![Układ](docs/uklad.svg)

- [Koncept i wyniki](docs/koncept.md)
- [Sterowanie](docs/sterowanie.md)
- [Części: odzysk, zakup, wydruk](docs/czesci.md)
- [Plan budowy i testy](docs/plan.md)
- [Ustalenia i przebieg analizy](docs/ustalenia.md)
- Obliczenia: [skrypt](tools/ramie.py), [wynik](docs/obliczenia.txt); rysunki: [skrypt](tools/rysunki.py)

Wersja 1 (ramię stacjonarne, zasięg 400 mm): [commit 3717129](https://github.com/giovo90/ramie-robotyczne/tree/37171292976488a13d111c6c0ab64164f710d62c). Projekt powiązany: [mk4-print-remover](https://github.com/giovo90/mk4-print-remover).
