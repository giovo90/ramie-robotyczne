# Narzędzia

Python 3: numpy, scipy, python-fcl, cadquery, ezdxf, cairosvg, openpyxl, gmsh, scikit-fem, pyamg, reportlab, pdfplumber. Film: Node, three, playwright, ffmpeg.
`cad` to polecenie z artefaktu 3D (Partdown CLI). `built.json` powstaje przez `cad MODEL --built built.json`.

| Skrypt | Co robi |
|---|---|
| `zloz.py MODEL` | składa `main.asm.txt` z tabeli części i pozycji |
| `cykl.py` | trajektorie: drzwi, odrywanie, pochylona płyta, prostowanie, przejazd ±400 mm |
| `pochylenie.py` | kąt tacy w funkcji posuwu, geometria śruby prostowania |
| `zlaczne.py` | wszystkie śruby, nakrętki i wkładki: spis i położenia |
| `kable.py` | przewody i prowadniki kablowe |
| `kolizje.py built.json main.asm.txt [--ugiecie=surowe\|regulacja]` | kolizje siatek 3D wzdłuż trajektorii, także dla ugiętego robota |
| `wysokosc.py built.json main.asm.txt` | największa wysokość wydruku |
| `masy.py built.json main.asm.txt` | masy i momenty na osiach |
| `ugiecia.py [MODEL]` | ugięcie końcówki; z katalogiem zapisuje zakładkę z suwakami |
| `ramka.py` | ugięcie z ramy 3D, niezależnie od `ugiecia.py` |
| `testy.py MODEL [nazwy]` | definicje testów wytrzymałości |
| `mes.py KATALOG_STEP [część]` | niezależny MES (gmsh + scikit-fem) |
| `podatnosci.json` | wyniki `mes.py`, czyta je `ugiecia.py` |
| `eksport.py MODEL built.json CAD` | STEP, STL i 3MF |
| `blachy_dxf.py KATALOG_STEP DXF` | DXF blach i lista zamówienia |
| `wzorniki.py KATALOG_STEP main.asm.txt PDF` | wzorniki wiercenia A4 1:1 |
| `sprawdz_wzorniki.py KATALOG_STEP PDF DXF` | mierzy gotowe wzorniki i DXF, porównuje z modelem |
| `sceny.py MODEL` | animacja w modelu 3D |
| `animacja.py`, `film.js` | film MP4 |
| `bom.py built.json main.asm.txt MODEL BOM` | BOM w CSV, XLSX i MD |
| `zlozenie.py MODEL built.json` | instrukcja montażu |
| `rysunek.py zlozenie.step built.json main.asm.txt pozycje.json RYSUNKI` | rysunek A1: DXF, SVG, PDF |
