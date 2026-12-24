# ramie-robotyczne

Uniwersalne ramię robotyczne z części pozostałych po konwersji Prusa MK3/S/+ → MK4. Pierwsze zadanie: wymiana arkusza z wydrukiem na MK4.

**Status:** koncept z obliczeniami. Nie ma jeszcze CAD ani firmware, nic nie zostało zbudowane.

| | |
|---|---|
| Kinematyka | SCARA, 4 osie: Z + J1 + J2 + J3 (obrót nadgarstka) + wymienne narzędzie |
| Zasięg | 400 mm do nadgarstka, 480 mm do krawędzi chwytaka |
| Skok Z | około 180 mm |
| Ładunek projektowy | arkusz + wydruk 0,5 kg (razem około 0,95 kg) |
| Sterowanie | ESP32-S3 + Einsy RAMBo; Raspberry Pi niepotrzebne |

![Układ](docs/uklad.svg)

- [Koncept i uzasadnienie](docs/koncept.md)
- [Sterowanie](docs/sterowanie.md)
- [Części: odzysk, zakup, wydruk](docs/czesci.md)
- [Plan budowy i testy](docs/plan.md)
- [Ustalenia i przebieg analizy](docs/ustalenia.md)
- Obliczenia: [skrypt](tools/ramie.py), [wynik](docs/obliczenia.txt); rysunki: [skrypt](tools/rysunki.py)

Projekt powiązany: [mk4-print-remover](https://github.com/giovo90/mk4-print-remover) (zmieniacz arkuszy, rozwiązanie alternatywne).
