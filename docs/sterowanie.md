# Sterowanie

Oprogramowanie jest odłożone na następny etap. Elektronika z BOM:

| Oś | Silnik | Sterownik | Przełożenie |
|---|---|---|---|
| X | NEMA23 z enkoderem | własny, STEP/DIR | 100 mm/obr. |
| Z | MK3 | TMC2209 | 3 mm/obr. |
| J1, J2 | MK3 | TMC2209 | 22,5 : 1 |
| J3 | MK3 | TMC2209 | 5 : 1 |
| Posuw | MK3 | TMC2209 | 32 mm/obr. |

ESP32-S3 wystarcza. Einsy z MK3 ma 4 kanały, a potrzeba 5, i nie mieści się w szafce na kolumnie, dlatego zostaje na zapas.

## Drukarki

Przez [PrusaLink w firmware MK4](https://github.com/prusa3d/Prusa-Firmware-Buddy/blob/master/lib/WUI/link_content/prusa_link_api_v1.cpp) ESP32 odczytuje stan i uruchamia kolejny plik ([specyfikacja](https://github.com/prusa3d/Prusa-Link-Web/blob/master/spec/openapi.yaml)). End G-code każdej drukarki ustawia stół w Y210 i podnosi głowicę min. 20 mm nad wydruk.

## Blokady

- Ruch Z przez poziom blatu tylko z ramieniem wzdłuż szyny, całym przed krawędzią.
- Przejazd X tylko z tacą cofniętą (przegub J3 na y = −12) albo z ramieniem całym przed krawędzią.
- Regał opróżniany od najniższego poziomu.
- Bazowanie po włączeniu: najpierw Z w górę, potem ramię, na końcu X. Przy starcie z ramieniem pod blatem wymagana decyzja operatora.
- Brak arkusza w PINDA, brak odpowiedzi drukarki, błąd serwonapędu X: stop i brak startu druku.
- Wyłącznik awaryjny odcina zasilanie napędów. Śruba Tr12×3 utrzymuje Z.
