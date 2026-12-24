# Blachy do wycięcia laserem

DXF w skali 1:1, jednostka mm, wymiary nominalne (bez korekty na szczelinę cięcia). Tolerancja ISO 2768-m, otwory +0,2/0, krawędzie bez gratu.

Warstwa `CIECIE` to obrys i otwory do wycięcia. Warstwa `OTWORY_MALE` to otwory o średnicy mniejszej niż grubość blachy: jeśli firma nie wytnie ich laserem, ma je wywiercić albo zaznaczyć środki do wiercenia.

| Plik | Materiał | Grubość [mm] | Sztuk | Wymiar [mm] | Otwory (gwinty wykonać po cięciu) | Uwagi | Masa 1 szt. [kg] |
|---|---|---|---|---|---|---|---|
| plyta_wozkow_X.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 10,0 | 2 | 276×94 | 2× Ø3.3 (gwint M4), 8× Ø4.5, 6× Ø6.5 | dwie takie same | 0,624 |
| plyta_osi_Z.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 10,0 | 1 | 100×162 | 8× Ø4.2 (gwint M5), 8× Ø4.5 |  | 0,43 |
| blacha_kolumny.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 5,0 | 2 | 74×1060 | 16× Ø3.3 (gwint M4 (tylko w jednej sztuce, pod szynę Z)), 22× Ø5.5, 8× fasolka | dwie takie same; prostowana, odchyłka płaskości do 0,5 mm na długości | 1,044 |
| plyta_silnika_X.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 5,0 | 1 | 194×116 | 1× Ø38.3, 6× Ø5.2, 5× Ø6.5 |  | 0,118 |
| plyta_silnika_J2_J3.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 5,0 | 2 | 74×92 | 1× Ø23, 4× Ø3.4, 4× Ø4.5 | dwie takie same; rozstaw otworów silnika sprawdzić przed zamówieniem (parametr rozstaw_srub) | 0,085 |
| zab_tacy.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 5,0 | 2 | 348×36 | 2× Ø3.3 (gwint M4) | dwa takie same; górna krawędź bez gratu | 0,095 |
| policzek_krzywka.dxf | EN AW-6082-T6 (zamiennie tylko 6061-T6) | 5,0 | 1 | 232×157 | 1× Ø10.1, 3× Ø5.5 | krawędź krzywki po cięciu wygładzić papierem 400, po niej toczy się rolka | 0,117 |
| policzek_oparcie.dxf | EN AW-6082-T6 (zamiennie tylko 6061-T6) | 5,0 | 1 | 104×105 | 1× Ø10.1, 3× Ø5.5 |  | 0,077 |
| nosnik_szczek.dxf | EN AW-6082-T6 (zamiennie 6061-T6 lub 5754-H22) | 5,0 | 1 | 51×124 | 8× Ø3.4, 2× Ø4.5 |  | 0,078 |
| szczeka_gorna.dxf | EN AW-6082-T6 (zamiennie tylko 6061-T6) | 5,0 | 1 | 52×138 | 2× Ø3.2, 4× Ø3.4, 1× Ø3.6 |  | 0,069 |
| zaczep_plyty.dxf | stal sprężynowa nierdzewna 1.4310 (C1300 lub twardsza) | 1,0 | 15 | 33×160 | 2× Ø3.2 | 1 na płytę, 15 = 4 drukarki + 11 w regałach | 0,042 |

Pliki powstają z modelu: `tools/blachy_dxf.py`.
