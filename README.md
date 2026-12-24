# ramie-robotyczne

Robot SCARA na szynie 5 m, który obsługuje dwie Prusy MK4, Bambu X1 i Bambu H2D: otwiera drzwi, odrywa płytę z wydrukiem, odkłada ją na końcu stołu i zakłada czystą.

**Status:** projekt v5 gotowy do sprawdzenia na prawdziwych wymiarach. Nic nie zostało zbudowane. Oprogramowanie w następnym etapie.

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
| Osie | X 4630 mm, Z 800 mm, J1, J2, J3, posuw szczęk 252 mm z pochyleniem 0–15° bez osobnego silnika |
| Zasięg | 600 mm w głąb stołu, 200 mm przed krawędź |
| Ruch pionowy | ±400 mm od środka blatu |
| Ładunek | wydruk 1 kg + płyta, na H2D razem 1,48 kg |
| Wysokość wydruku | do 190 mm na MK4 i X1, 200 mm na H2D |
| Masa jezdna | 23,2 kg bez ładunku |
| Profil aluminiowy | jeden przekrój: 20×40 rowek 6, razem 4,05 m |
| Wydruki | maks. 6 obrysów, 20 % wypełnienia, razem 7,6 kg |
| Sterowanie | ESP32-S3 |

- [Konstrukcja](docs/koncept.md)
- [Co zmierzyć i kolejność budowy](docs/plan.md)
- [Sterowanie](docs/sterowanie.md)
- [Ustalenia i przebieg analizy](docs/ustalenia.md)
- [Narzędzia do przeliczenia modelu](cad/tools/README.md)

Poprzednie wersje: [v4, tylko MK4, stopki](https://github.com/giovo90/ramie-robotyczne/tree/50abb1b), [v3, profil 40×80 i rury](https://github.com/giovo90/ramie-robotyczne/tree/12f237c), [v2, koncept na szynie](https://github.com/giovo90/ramie-robotyczne/tree/6c92ebf), [v1, ramię stacjonarne](https://github.com/giovo90/ramie-robotyczne/tree/37171292976488a13d111c6c0ab64164f710d62c). Projekt powiązany: [mk4-print-remover](https://github.com/giovo90/mk4-print-remover).
