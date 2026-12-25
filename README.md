# ramie-robotyczne

Robot SCARA na szynie 5 m, który obsługuje dwie Prusy MK4, Bambu X1 i Bambu H2D: otwiera drzwi, odrywa płytę z wydrukiem, odkłada ją na końcu stołu i zakłada czystą.

**Status:** projekt v6 gotowy do sprawdzenia na prawdziwych wymiarach. Nic nie zostało zbudowane. Oprogramowanie w następnym etapie.

![Cykl wymiany](cad/animacja/podglad.jpg)

| | |
|---|---|
| Model 3D (ruchome osie, edycja, naprężenia, ugięcia, montaż) | [artefakt na claude.ai](https://claude.ai/artifact/MVUqjrwfSEiUWXwmuv7py4), źródła w [cad/model](cad/model) |
| Animacja | [cykl.mp4](cad/animacja/cykl.mp4) |
| Rysunek złożeniowy | [PDF, 4 × A1](cad/rysunki/rysunek_zlozeniowy.pdf), DXF w [cad/rysunki](cad/rysunki) |
| BOM | [tabela](cad/bom/bom.md), [XLSX](cad/bom/bom.xlsx), [CSV](cad/bom/bom.csv) |
| Blachy do lasera | [DXF 1:1](cad/dxf), [lista zamówienia](cad/dxf/zamowienie.md), [XLSX](cad/dxf/zamowienie.xlsx) |
| Wzorniki wiercenia | [PDF A4, 1:1](cad/wzorniki/wzorniki_A4.pdf) |
| Analiza wytrzymałości | [docs/analiza.md](docs/analiza.md) |
| Pliki do wykonania | [STEP](cad/step), [STL](cad/stl), [3MF](cad/3mf) |

| Parametr | Wartość |
|---|---|
| Osie | X 4630 mm, Z 812 mm, J1, J2, J3, posuw szczęk 252 mm, którego ostatnie 16 mm prostuje tacę z 15° do poziomu |
| Zasięg | 600 mm w głąb stołu, 200 mm przed krawędź |
| Ruch pionowy | ±400 mm od środka blatu |
| Ładunek | wydruk 1 kg + płyta, na H2D razem 1,48 kg |
| Wysokość wydruku | do 180 mm na MK4 i X1, na H2D sprawdzone 200 mm w pełnym cyklu |
| Masa jezdna | 26,3 kg bez ładunku |
| Profil aluminiowy | jeden przekrój: 20×40 rowek 6, razem 4,05 m |
| Wydruki | maks. 6 obrysów, 20 % wypełnienia, razem 22,7 kg, w tym regały i półki |
| Ugięcie z pełnym ładunkiem | 16–21 mm, z tego 5–7 mm od ładunku; reszta znika po nauczeniu wysokości |
| Blachy | jeden arkusz EN AW-6082-T6 5 mm; zaczep płyty 1.4310 1 mm |
| Czujniki | 7 mikroprzełączników, 2 PINDA z MK3 |
| Sterowanie | ESP32-S3 |

- [Konstrukcja](docs/koncept.md)
- [Co zmierzyć i kolejność budowy](docs/plan.md)
- [Sterowanie](docs/sterowanie.md)
- [Ustalenia i przebieg analizy](docs/ustalenia.md)
- [Narzędzia do przeliczenia modelu](cad/tools/README.md)

Poprzednie wersje: [v5, chwytak z krzywką](https://github.com/giovo90/ramie-robotyczne/tree/d5a87fb), [v4, tylko MK4, stopki](https://github.com/giovo90/ramie-robotyczne/tree/50abb1b), [v3, profil 40×80 i rury](https://github.com/giovo90/ramie-robotyczne/tree/12f237c), [v2, koncept na szynie](https://github.com/giovo90/ramie-robotyczne/tree/6c92ebf), [v1, ramię stacjonarne](https://github.com/giovo90/ramie-robotyczne/tree/37171292976488a13d111c6c0ab64164f710d62c). Projekt powiązany: [mk4-print-remover](https://github.com/giovo90/mk4-print-remover).
