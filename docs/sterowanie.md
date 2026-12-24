# Sterowanie

Oprogramowanie jest odłożone na następny etap. Elektronika z BOM:

| Oś | Silnik | Sterownik | Przełożenie |
|---|---|---|---|
| X | NEMA23 z enkoderem | własny, STEP/DIR | 100 mm/obr. |
| Z | MK3 | TMC2209 | 3 mm/obr. |
| J1, J2 | MK3 | TMC2209 | 22,5 : 1 |
| J3 | MK3 | TMC2209 | 5 : 1 |
| Posuw i pochylenie | MK3 | TMC2209 | 32 mm/obr., kąt z krzywki |
| Szczęki | serwo 25 kg·cm, 6 V | PWM z ESP32 | 0° zamknięte, 14,5° otwarte |

ESP32-S3 wystarcza. Einsy z MK3 ma 4 kanały, a potrzeba 5, i nie mieści się w szafce na kolumnie, dlatego zostaje na zapas.

## Drukarki

Przez [PrusaLink w firmware MK4](https://github.com/prusa3d/Prusa-Firmware-Buddy/blob/master/lib/WUI/link_content/prusa_link_api_v1.cpp) ESP32 odczytuje stan i uruchamia kolejny plik ([specyfikacja](https://github.com/prusa3d/Prusa-Link-Web/blob/master/spec/openapi.yaml)). End G-code MK4 ustawia stół w Y210 i podnosi głowicę do Z 210. X1 i H2D: stół w pozycji wymiany, głowica z tyłu; sposób komunikacji do ustalenia razem z oprogramowaniem.

## Blokady

- Ruch Z przez poziom blatu tylko z ramieniem wzdłuż szyny, całym przed krawędzią.
- Przejazd X tylko z posuwem na 40 mm (chwytak w poziomie) i tacą cofniętą albo z ramieniem całym przed krawędzią. Krzywka sięga 118 mm pod płytę, dlatego płyta jedzie min. 135 mm nad blatem.
- Wjazd do X1 i H2D tylko po potwierdzeniu otwartych drzwi, odjazd X dopiero po zamknięciu lub przy drzwiach w pełni otwartych.
- Szczęki otwierać tylko, gdy płyta leży na stole, półce lub w regale.
- Regał opróżniany od najniższego poziomu.
- Bazowanie po włączeniu: najpierw Z w górę, potem ramię, na końcu X. Przy starcie z ramieniem pod blatem wymagana decyzja operatora.
- Brak płyty w PINDA, brak odpowiedzi drukarki, błąd serwonapędu X: stop i brak startu druku.
- Wyłącznik awaryjny odcina zasilanie napędów. Śruba Tr12×3 utrzymuje Z.
