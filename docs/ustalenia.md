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
| 2026-12-24 | Blat: sklejka 32 mm, 5200 × 900 mm, wierzch 890 mm od podłogi, nogi schowane w głębi | użytkownik |
| 2026-12-24 | Zakres: kompletny projekt inżynierski, wszystko edytowalne i na GitHubie; oprogramowanie później | użytkownik |
| 2026-12-24 | Nogi 70×70, 250 mm od krawędzi, x = ±800 i ±2400 | założenie, do zmierzenia |
| 2026-12-24 | Narzędzie: podajnik z tacą zamiast zatrzasku na serwie | analiza |
| 2026-12-24 | Einsy zastąpiona przez TMC2209, bo potrzeba 5 kanałów | analiza |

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

### Wersja 3: projekt inżynierski

1. **Narzędzie.** Arkusz 0,5 mm trzymany za przód ugiąłby się o 27 mm pod 1 kg. Dodano tacę i posuw na piątym silniku MK3.
2. **Przełożenie J1, J2.** Ramię nie ciągnie już arkusza całym zasięgiem, więc 40:1 zmieniono na 22,5:1 (przekładnia planetarna + pas).
3. **Człony.** Czop wsuwany w rurę pękał w analizie (współczynnik 0,88). Zastąpiły go dwie rury skręcone na wylot z drukowanym rdzeniem (2,5–6,9).
4. **Stopka.** Drukowana listwa 0,7 mm pękała (0,14). Zastąpiła ją nakładka ze stali sprężynowej 1 mm (5,8).
5. **Kolizje w 3D.** Końce tacy zahaczały o stopki sąsiednich arkuszy. Dodano cofnięcie tacy przed przejazdem i zasadę opróżniania regału od dołu.
6. **Przegląd montażu.** Poprawione: śruby silnika Z od dołu głowicy, zacisk końca pasa X, piasta koła J3 na dwie śruby, kolejność składania podajnika.
7. **Bezpieczeństwo.** Stół z robotem może się przechylić, gdy ktoś siądzie na krawędzi. Dodano mocowanie do ściany lub podłogi.
8. **Weryfikacja.** 15 testów wytrzymałości, drugi niezależny solver, kolizje po wszystkich poprawkach: [analiza](analiza.md).

## Otwarte

- Pomiary 1–9 z [planu](plan.md).
- Oprogramowanie.
