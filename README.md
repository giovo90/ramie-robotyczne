# ramie-robotyczne

Robot SCARA na szynie 5 m, który obsługuje cztery drukarki Prusa MK4: zdejmuje arkusz z wydrukiem, odkłada go na końcu stołu i zakłada czysty.

**Status:** projekt v3 gotowy do sprawdzenia na prawdziwych wymiarach. Nic nie zostało zbudowane. Oprogramowanie w następnym etapie.

![Cykl wymiany](cad/animacja/podglad.jpg)

| | |
|---|---|
| Model 3D (ruchome osie, edycja, naprężenia, ugięcia, montaż) | [artefakt na claude.ai](https://claude.ai/artifact/MVUqjrwfSEiUWXwmuv7py4), źródła w [cad/model](cad/model) |
| Animacja | [cykl.mp4](cad/animacja/cykl.mp4) |
| Rysunek złożeniowy | [PDF, 3 × A1](cad/rysunki/rysunek_zlozeniowy.pdf), DXF w [cad/rysunki](cad/rysunki) |
| BOM | [tabela](cad/bom/bom.md), [XLSX](cad/bom/bom.xlsx), [CSV](cad/bom/bom.csv) |
| Analiza wytrzymałości | [docs/analiza.md](docs/analiza.md) |
| Pliki do wykonania | [STEP](cad/step), [STL](cad/stl), [3MF](cad/3mf) |

| Parametr | Wartość |
|---|---|
| Osie | X 4630 mm, Z 800 mm, J1, J2, J3, posuw arkusza 252 mm |
| Zasięg | 600 mm w głąb stołu, 200 mm przed krawędź |
| Ruch pionowy | ±400 mm od środka blatu |
| Ładunek | wydruk 1 kg + arkusz 0,39 kg |
| Masa jezdna | około 22 kg bez ładunku |
| Sterowanie | ESP32-S3 |

- [Konstrukcja](docs/koncept.md)
- [Co zmierzyć i kolejność budowy](docs/plan.md)
- [Sterowanie](docs/sterowanie.md)
- [Ustalenia i przebieg analizy](docs/ustalenia.md)
- [Narzędzia do przeliczenia modelu](cad/tools/README.md)

Poprzednie wersje: [v2, koncept na szynie](https://github.com/giovo90/ramie-robotyczne/tree/6c92ebf), [v1, ramię stacjonarne](https://github.com/giovo90/ramie-robotyczne/tree/37171292976488a13d111c6c0ab64164f710d62c). Projekt powiązany: [mk4-print-remover](https://github.com/giovo90/mk4-print-remover).
