# Blachy do wycięcia laserem

DXF w skali 1:1, jednostka mm, wymiary nominalne (bez korekty na szczelinę cięcia). Tolerancja ISO 2768-m, otwory +0,2/0, krawędzie bez gratu.

Warstwa `CIECIE` to obrys i otwory do wycięcia. Warstwa `OTWORY_MALE` to otwory o średnicy mniejszej niż grubość blachy: jeśli firma nie wytnie ich laserem, ma je wywiercić albo zaznaczyć środki do wiercenia.

| Plik | Materiał | Grubość [mm] | Sztuk | Wymiar [mm] | Otwory (gwinty wykonać po cięciu) | Uwagi | Masa 1 szt. [kg] |
|---|---|---|---|---|---|---|---|
| plyta_wozkow_X.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 10,0 | 2 | 276×94 | 2× Ø3.3 (gwint M4), 4× Ø4.2 (gwint M5), 8× Ø4.5, 6× Ø6.5 | dwie takie same | 0,689 |
| plyta_osi_Z.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 10,0 | 1 | 100×162 | 8× Ø4.2 (gwint M5), 8× Ø4.5 |  | 0,43 |
| blacha_kolumny.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 5,0 | 2 | 74×1060 | 16× Ø3.3 (gwint M4 (tylko w jednej sztuce, pod szynę Z)), 22× Ø5.5, 8× fasolka | dwie takie same; prostowana, odchyłka płaskości do 0,5 mm na długości | 1,044 |
| plyta_silnika_J2_J3.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 5,0 | 2 | 74×92 | 1× Ø23, 4× Ø3.4, 4× Ø4.5 | dwie takie same; rozstaw otworów silnika sprawdzić przed zamówieniem (parametr rozstaw_srub) | 0,085 |
| zab_tacy.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 5,0 | 2 | 336×20 | 2× Ø3.3 (gwint M4) | dwa takie same; górna krawędź bez gratu | 0,09 |
| nakladka_stopki.dxf | stal sprężynowa 1.4310, stan C1300 lub twardszy | 1,0 | 12 | 35×120 | 6× Ø3.2 | 1 na arkusz, 12 = pełna obsada | 0,033 |

Pliki powstają z modelu: `tools/blachy_dxf.py`.
