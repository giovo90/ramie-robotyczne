# Sterowanie

**ESP32-S3 + jedna Einsy wystarcza** także dla 5 osi i 4 drukarek. Raspberry Pi będzie potrzebne dopiero przy rozpoznawaniu obrazu z kamery lub ROS.

```
4x MK4 <-- Wi-Fi, PrusaLink --> ESP32-S3 <-- UART --> Einsy (Marlin) --> Z, J1, J2, J3
                                  |-- serwo, PINDA         '-- STEP/DIR --> serwonapęd X
                                  '-- panel WWW, kolejka
```

ESP32 i Einsy jeżdżą na wózku. Prowadnikiem kablowym idzie tylko zasilanie i obwód wyłącznika awaryjnego.

| ESP32-S3 | Einsy |
|---|---|
| kolejka wymian dla 4 drukarek | rampy i synchronizacja osi |
| kinematyka, strefy zakazane, limity | prądy TMC2130 przez SPI |
| rozmowa z drukarkami, panel WWW | bazowanie na krańcówkach |

## Osie

| Oś | Wyjście Einsy | Silnik | Kroki |
|---|---|---|---|
| X (szyna) | STEP/DIR na wolnych pinach złącza P1 | NEMA23 z enkoderem i sterownikiem | 16 / mm (1600 imp./obr., 100 mm/obr.) |
| Z | kanał Z | MK3 | 533,3 / mm (1/8) |
| J1 | kanał X | MK3 | 355,6 / ° (1/16) |
| J2 | kanał Y | MK3 | 355,6 / ° (1/16) |
| J3 | kanał E | MK3 | 44,4 / ° (1/16) |

- Marlin obsługuje [płytę Einsy](https://github.com/MarlinFirmware/Marlin/blob/2.1.x/Marlin/src/pins/rambo/pins_EINSY_RAMBO.h) i dodatkowe osie, w tym obrotowe. Konfiguracja z 5 osiami nie została skompilowana.
- X, Z i ramię nie muszą jechać jednocześnie z pełną prędkością. ATmega2560 ma ograniczoną częstotliwość kroków, więc limity ustala ESP32.
- UART: złącze P3 Einsy, piny 16 (RX2) i 17 (TX2), 5 V, przez konwerter poziomów. Silniki MK3: maks. [0,94 A RMS](https://reprap.org/wiki/EinsyRambo).

## Drukarki

Przez [PrusaLink w firmware MK4](https://github.com/prusa3d/Prusa-Firmware-Buddy/blob/master/lib/WUI/link_content/prusa_link_api_v1.cpp) ESP32 odczytuje stan i uruchamia kolejny plik ([specyfikacja](https://github.com/prusa3d/Prusa-Link-Web/blob/master/spec/openapi.yaml)). End G-code każdej drukarki ustawia stół w Y210 i podnosi głowicę min. 30 mm nad wydruk.

## Blokady

- Ruch Z przez poziom blatu tylko z ramieniem wzdłuż szyny, całym przed krawędzią.
- Przejazd X tylko z ramieniem złożonym do pasa 0–330 mm nad blatem albo przed krawędzią.
- Bazowanie po włączeniu: najpierw Z w górę, potem ramię, na końcu X. Przy starcie z ramieniem pod blatem wymagana decyzja operatora.
- Brak arkusza w PINDA, brak odpowiedzi drukarki, błąd serwonapędu X: stop i brak startu druku.
- Wyłącznik awaryjny odcina zasilanie napędów. Śruba Tr12×3 utrzymuje Z.
