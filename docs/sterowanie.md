# Sterowanie

**ESP32-S3 + Einsy wystarcza.** Kinematyka odwrotna ma rozwiązanie jawne (kilka funkcji trygonometrycznych na punkt), a impulsy STEP generuje Einsy. Raspberry Pi będzie potrzebne dopiero przy rozpoznawaniu obrazu z kamery lub ROS.

```
MK4 <-- Wi-Fi, PrusaLink --> ESP32-S3 <-- UART --> Einsy (Marlin) --> 5 silników
                               |-- serwo narzędzia
                               |-- PINDA (arkusz w chwytaku)
                               '-- panel WWW
```

## Podział zadań

| ESP32-S3 | Einsy |
|---|---|
| sekwencje, kinematyka, limity, panel WWW | rampy i synchronizacja osi |
| dzielenie toru na krótkie odcinki G1 w stopniach | prądy TMC2130 przez SPI |
| rozmowa z drukarką | bazowanie na krańcówkach |

## Kanały Einsy

| Kanał | Oś | Silnik | Kroki (1/16) |
|---|---|---|---|
| Z | Z | 2× Z ze śrubą | 400 / mm |
| X | J1 | X | 88,889 / ° |
| Y | J2 | Y | 88,889 / ° |
| E | J3 jako oś obrotowa `I` | E lub X z drugiego zestawu | 44,444 / ° |

- Marlin obsługuje [płytę Einsy](https://github.com/MarlinFirmware/Marlin/blob/2.1.x/Marlin/src/pins/rambo/pins_EINSY_RAMBO.h) i osie obrotowe (`AXIS4_ROTATES`). Przepięcie pinów E (STEP 34, DIR 43, EN 26, CS 66) na oś `I` nie zostało skompilowane.
- Wbudowane tryby SCARA w Marlinie nie są używane, bo kinematykę razem z nadgarstkiem liczy ESP32.
- UART: złącze P3 Einsy, piny 16 (RX2) i 17 (TX2), 5 V. Konieczny konwerter poziomów do 3,3 V.
- Limit prądu: [0,94 A RMS na sterownik](https://reprap.org/wiki/EinsyRambo). Oba silniki Z dzielą jeden kanał.

## Drukarka

Firmware MK4 ma w PrusaLink [wysłanie pliku, start wydruku i odczyt stanu](https://github.com/prusa3d/Prusa-Firmware-Buddy/blob/master/lib/WUI/link_content/prusa_link_api_v1.cpp) ([specyfikacja](https://github.com/prusa3d/Prusa-Link-Web/blob/master/spec/openapi.yaml)). W tym API nie ma wysyłania pojedynczego G-code, dlatego ruchy stołu będą krótkimi plikami:

- `stol_tyl.gcode`: powolny ruch Y210 → Y−4,
- `stol_przod.gcode`: powolny ruch Y−4 → Y210.

Do sprawdzenia: czy MK4 startuje taki plik bez pytań i bez bazowania. Bazowanie przy trzymanym arkuszu jest niedopuszczalne. Plan zapasowy: ruchy w end G-code głównego wydruku i synchronizacja czasem lub przez GPIO Hackerboard.

## Bezpieczeństwo

- Wyłącznik awaryjny odcina 24 V silników. Z może wtedy opaść, stąd test 4 w [planie](plan.md).
- Brak odpowiedzi drukarki, brak arkusza w PINDA albo przekroczony czas: stop i brak startu druku.
