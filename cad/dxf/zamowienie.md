# Blachy do wycięcia laserem

DXF w skali 1:1, jednostka mm, wymiary nominalne (bez korekty na szczelinę cięcia). Tolerancja ISO 2768-m, otwory +0,2/0, krawędzie bez gratu.

Wszystkie części aluminiowe są z jednej blachy 5 mm. Pogłębienia i gwinty robi się po cięciu, w DXF jest średnica pod gwint.

Warstwa `CIECIE` to obrys i otwory do wycięcia. Warstwa `OTWORY_MALE` to otwory o średnicy mniejszej niż grubość blachy: jeśli firma nie wytnie ich laserem, ma je wywiercić albo zaznaczyć środki do wiercenia.

| Plik | Materiał | Grubość [mm] | Sztuk | Wymiar [mm] | Otwory (gwinty wykonać po cięciu) | Uwagi | Masa 1 szt. [kg] |
|---|---|---|---|---|---|---|---|
| plyta_wozkow_X.dxf | EN AW-6082-T6 (zamiennie 6061-T6) | 5,0 | 4 | 276×94 | 2× Ø3.3 (gwint M4), 8× Ø5, 6× Ø6.5 | cztery takie same, pracują parami jedna na drugiej; po gwincie zdjąć zadzior | 0,312 |
| plyta_osi_Z.dxf | EN AW-6082-T6 (zamiennie 6061-T6) | 5,0 | 2 | 115×162 | 3× Ø4.2 (gwint M5), 8× Ø4.8, 6× Ø5 (gwint M6) | dwie jedna na drugiej: skręcić śrubami M4 przez otwory Ø4,8 i gwintować razem | 0,244 |
| blacha_kolumny.dxf | EN AW-6082-T6 (zamiennie 6061-T6) | 5,0 | 2 | 74×1060 | 16× Ø3.3 (gwint M4 (tylko w jednej sztuce, pod szynę Z)), 22× Ø5.5, 8× fasolka | dwie takie same; prostowana, odchyłka płaskości do 0,5 mm na długości | 1,044 |
| plyta_silnika_X.dxf | EN AW-6082-T6 (zamiennie 6061-T6) | 5,0 | 1 | 194×116 | 1× Ø38.3, 2× Ø4.2 (gwint M5), 4× Ø5.2, 5× Ø6.5; 4× Ø5.2 pogłębić stożkowo 90° do Ø10.4 |  | 0,118 |
| plyta_silnika_J1.dxf | EN AW-6082-T6 (zamiennie 6061-T6) | 5,0 | 1 | 100×70 | 1× Ø23, 4× Ø3.4, 4× fasolka | rozstaw otworów przekładni sprawdzić przed zamówieniem (parametr rozstaw_srub) | 0,085 |
| plyta_silnika_J2_J3.dxf | EN AW-6082-T6 (zamiennie 6061-T6) | 5,0 | 2 | 74×92 | 1× Ø23, 4× Ø3.4, 4× Ø4.5 | dwie takie same; rozstaw otworów silnika i przekładni sprawdzić przed zamówieniem (parametr rozstaw_srub) | 0,085 |
| zab_tacy.dxf | EN AW-6082-T6 (zamiennie 6061-T6) | 5,0 | 2 | 348×36 | 2× Ø3.3 (gwint M4) | dwa takie same; górna krawędź bez gratu | 0,095 |
| policzek_zderzak.dxf | EN AW-6082-T6 (zamiennie 6061-T6) | 5,0 | 1 | 104×111 | 1× Ø10.1, 5× Ø5.5 | niesie klocek śruby prostowania | 0,072 |
| policzek_prosty.dxf | EN AW-6082-T6 (zamiennie 6061-T6) | 5,0 | 1 | 104×38 | 1× Ø10.1, 3× Ø5.5 |  | 0,025 |
| nosnik_szczek.dxf | EN AW-6082-T6 (zamiennie 6061-T6) | 5,0 | 1 | 51×124 | 2× Ø2.5 (gwint M3), 6× Ø3.4, 2× Ø4.5; 2× Ø3.4 pogłębić stożkowo 90° do Ø6.4; 2× Ø4.5 pogłębić stożkowo 90° do Ø8.6 (Ø3,4 od dołu, Ø4,5 od góry) |  | 0,077 |
| szczeka_gorna.dxf | EN AW-6082-T6 (zamiennie 6061-T6) | 5,0 | 1 | 52×138 | 2× Ø3.2, 4× Ø3.4, 1× Ø3.6 |  | 0,069 |
| zaczep_plyty.dxf | stal sprężynowa nierdzewna 1.4310 (C1300 lub twardsza) | 1,0 | 15 | 33×160 | 2× Ø3.2 | 1 na płytę, 15 = 4 drukarki + 11 w regałach; jedyna część z innej blachy | 0,042 |

Pliki powstają z modelu: `tools/blachy_dxf.py`.
