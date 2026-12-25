# Sterowanie

Oprogramowanie jest odłożone na następny etap. Elektronika z BOM:

| Oś | Silnik | Sterownik | Przełożenie |
|---|---|---|---|
| X | NEMA23 z enkoderem | własny, STEP/DIR | 100 mm/obr. |
| Z | MK3 | TMC2209 | 3 mm/obr. |
| J1, J2 | MK3 | TMC2209 | 22,5 : 1 |
| J3 | MK3 | TMC2209 | 5 : 1 |
| Posuw i pochylenie | MK3 | TMC2209, prąd do 60 % | 5 : 1, 8 mm/obr. silnika; ostatnie 16 mm prostuje tacę |
| Szczęki | serwo 25 kg·cm, 6 V | PWM z ESP32 | 0° zamknięte, 14,5° otwarte |

ESP32-S3 wystarcza. Einsy z MK3 ma 4 kanały, a potrzeba 5, i nie mieści się w szafce na kolumnie, dlatego zostaje na zapas.

## Czujniki

| Czujnik | Sztuk | Podłączenie |
|---|---|---|
| Krańcówki J1, J2, J3 | 3 | mikroprzełącznik, styk NC do MCP23017 |
| Taca 0° i 15° | 2 | jak wyżej |
| Końce osi Z | 2 | jak wyżej |
| PINDA: pozycja kolumny na X | 1 | przez konwerter poziomów na wejście ESP32 |
| PINDA: zaczep płyty w szczękach | 1 | przez konwerter poziomów na wejście ESP32 |

Styki NC, więc urwany przewód wygląda jak zadziałanie i zatrzymuje ruch. MCP23017 ma wewnętrzne rezystory podciągające, każda krańcówka to dwa przewody.

- Ramię: krzywka na kole naciska rolkę w pozycji bazowej. Program sprawdza ją przy każdym przejeździe i porównuje z liczbą kroków.
- Kolumna: flaga przy każdej stacji. Po dojeździe PINDA musi widzieć flagę, inaczej stop.
- Taca: przejazd X tylko przy zadziałanym przełączniku 0°, chwytanie tylko przy zadziałanym 15°.

## Ugięcie

Program musi mieć dwie rzeczy, bez nich płyta zahacza tyłem o stół lub półkę:

1. Wysokość każdej stacji nauczoną na maszynie, z pustą tacą.
2. Poprawkę Z od ładunku: od 5 do 7 mm w górę przy 1,48 kg, zależnie od położenia ([wartości](analiza.md#ugięcie-na-środku-płyty-h2d-przy-148-kg)).

## Drukarki

Przez [PrusaLink w firmware MK4](https://github.com/prusa3d/Prusa-Firmware-Buddy/blob/master/lib/WUI/link_content/prusa_link_api_v1.cpp) ESP32 odczytuje stan i uruchamia kolejny plik ([specyfikacja](https://github.com/prusa3d/Prusa-Link-Web/blob/master/spec/openapi.yaml)). End G-code MK4 ustawia stół w Y210 i podnosi głowicę do Z 210. X1 i H2D: stół w pozycji wymiany, głowica z tyłu; sposób komunikacji do ustalenia razem z oprogramowaniem.

## Blokady

- Ruch Z przez poziom blatu tylko z ramieniem wzdłuż szyny, całym przed krawędzią.
- Przejazd X tylko z posuwem na 40 mm i zadziałanym przełącznikiem 0°, z tacą cofniętą albo z ramieniem całym przed krawędzią.
- Wjazd do X1 i H2D tylko po potwierdzeniu otwartych drzwi, odjazd X dopiero po zamknięciu lub przy drzwiach w pełni otwartych.
- Prąd posuwu ograniczony do 60 %: przy pełnym prądzie zablokowany posuw ciśnie w śrubę prostowania z siłą około 300 N.
- Szczęki otwierać tylko, gdy płyta leży na stole, półce lub w regale.
- Regał opróżniany od najniższego poziomu.
- Bazowanie po włączeniu: najpierw Z w górę, potem ramię, na końcu X. Przy starcie z ramieniem pod blatem wymagana decyzja operatora.
- Brak płyty w PINDA, brak odpowiedzi drukarki, błąd serwonapędu X: stop i brak startu druku.
- Wyłącznik awaryjny odcina zasilanie napędów. Śruba Tr12×3 utrzymuje Z.
