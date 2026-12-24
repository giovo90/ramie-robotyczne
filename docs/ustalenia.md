# Ustalenia i przebieg analizy

Każdą nową decyzję i daną dopisujemy tutaj.

| Data | Ustalenie | Źródło |
|---|---|---|
| 2026-12-24 | Cel: uniwersalne ramię, które może też zdejmować wydruki | użytkownik |
| 2026-12-24 | Większość części mechanicznych drukowana 3D | użytkownik |
| 2026-12-24 | Sterowanie na ESP32, a Raspberry Pi tylko gdy ESP32 nie wystarczy | użytkownik |
| 2026-12-24 | Pliki i przebieg analizy zapisujemy w repozytorium GitHub | użytkownik |
| 2026-12-24 | Powstanie ramię albo zmieniacz arkuszy; części zmieniacza są dostępne | użytkownik |
| 2026-12-24 | Dostępne są dwa zestawy części | użytkownik |
| 2026-12-24 | „Dwa zestawy” = dwa komplety po konwersji MK3 → MK4 | interpretacja |

## Przebieg

1. **Dane wejściowe** z `mk4-print-remover`: części, wymiary założone, siły, ograniczenia MK4.
2. **Kinematyka.** Ramię przegubowe odrzucone: bark wymagałby przełożenia około 110:1 i min. 6 silników. SCARA używa osi Z z MK3 wprost.
3. **Ściąganie arkusza.** Ramię samo nie wyciągnie 30 N przy zgiętym łokciu (5,2 Nm wobec 1,9 Nm). Dlatego arkusz trzyma prawie wyprostowane ramię, a ruch wykonuje stół drukarki.
4. **Kolizje.** Pierwszy układ (kolumna 45 mm za osią J1, stojak czystych arkuszy pod −60°) kolidował z kolumną. Poprawka: kolumna 80 mm za osią, stojak pod −55°.
5. **Drugi zestaw części** pozwolił użyć 4 prętów zamiast 2, co zmniejszyło o połowę obciążenie na pręt i łożysko.
6. **Sterowanie.** ESP32 liczy tor, Einsy napędza silniki.

## Otwarte

- Wyniki testów 1–5 i pomiary z [planu](plan.md).
- Rzeczywisty skład obu zestawów (pełny MK4 czy MK3.9).
