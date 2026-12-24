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
| 2026-12-24 | Uniesienie przodu arkusza: 18 N, wyciągnięcie: 15 N | pomiar użytkownika |
| 2026-12-24 | Zasięg 800 mm: 600 mm w głąb stołu i 200 mm do tyłu | użytkownik |
| 2026-12-24 | SCARA zaakceptowana; baza jeździ po prowadnicach liniowych na blacie i pod blatem, szyna 5 m, 4 drukarki | użytkownik |
| 2026-12-24 | Ładunek: do 1 kg wydruku + arkusz około 100 g | użytkownik |
| 2026-12-24 | Arkusz liczony jako 390 g, bo 100 g oznaczałoby stal 0,21 mm | założenie, do zważenia |
| 2026-12-24 | Wydruki odkładane na końcu stołu | użytkownik |
| 2026-12-24 | Ruch narzędzia ±400 mm względem prowadnic: wykonalny pod warunkami z [konceptu](koncept.md) | analiza |

## Przebieg

### Wersja 1: ramię stacjonarne

1. **Dane wejściowe** z `mk4-print-remover`: części, wymiary założone, siły, ograniczenia MK4.
2. **Kinematyka.** Ramię przegubowe odrzucone: bark wymagałby przełożenia około 110:1 i min. 6 silników. SCARA używa osi Z z MK3 wprost.
3. **Ściąganie arkusza.** Ramię samo nie wyciągnie 30 N przy zgiętym łokciu (5,2 Nm wobec 1,9 Nm). Dlatego arkusz trzyma prawie wyprostowane ramię, a ruch wykonuje stół drukarki.
4. **Kolizje.** Pierwszy układ (kolumna 45 mm za osią J1, stojak czystych arkuszy pod −60°) kolidował z kolumną. Poprawka: kolumna 80 mm za osią, stojak pod −55°.
5. **Drugi zestaw części** pozwolił użyć 4 prętów zamiast 2, co zmniejszyło o połowę obciążenie na pręt i łożysko.
6. **Sterowanie.** ESP32 liczy tor, Einsy napędza silniki.

### Wersja 2: ramię na szynie

1. **Zasięg.** Oś J1 leży 110 mm przed krawędzią, więc 600 mm w głąb wymaga członów 2 × 320 mm.
2. **Napęd ramienia.** Przełożenie 10:1 daje 1,9 Nm, a wyciąganie arkusza wymaga 4,7 Nm. Stąd 40:1.
3. **Wyciąganie.** Zmierzone 15 N pozwala ramieniu ciągnąć samemu. Ruch stołem drukarki z wersji 1 nie jest potrzebny.
4. **Ruch ±400 mm.** Możliwy dzięki kolumnie przed krawędzią. Śruby i pręty 320 mm z MK3 odpadają.
5. **Ustawienie drukarek.** Wyciągnięty arkusz potrzebuje 345 mm między krawędzią blatu a drukarką.
6. **Szyny.** Nośność HGR15 wielokrotnie wystarcza. Krytyczna jest sztywność blatu.

## Otwarte

- Testy 3–5 i pomiary z [planu](plan.md).
- Masa arkusza.
- Skład obu zestawów części.
