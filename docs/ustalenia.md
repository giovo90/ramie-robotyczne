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
| 2026-12-24 | Wydruki: maksymalnie 6 obrysów i 20 % wypełnienia | użytkownik |
| 2026-12-24 | Wzorniki wiercenia 1:1 z drukarki biurowej, przykładane do profilu | użytkownik |
| 2026-12-24 | Elementy z blachy w DXF, cięte w firmie laserem | użytkownik |
| 2026-12-24 | Tylko jeden przekrój profilu aluminiowego | użytkownik |
| 2026-12-24 | Po każdej zmianie aktualne wszystkie dane, w tym masy i wytrzymałość | użytkownik |
| 2026-12-24 | Profil 20×40 rowek 6 | analiza |
| 2026-12-24 | Chwytak zaciska płytę od góry i od dołu: dwie powierzchnie chwytne na dole, dwie na górze, z gumą | użytkownik |
| 2026-12-24 | Drukarki od lewej: MK4, MK4, Bambu X1, Bambu H2D | użytkownik |
| 2026-12-24 | Pasek osi wzdłużnej pod blatem albo od przodu; wybrano pod blatem | użytkownik, analiza |
| 2026-12-24 | Drzwi X1 i H2D otwiera samo ramię, sekwencja na etapie oprogramowania | użytkownik |
| 2026-12-24 | Chwyt pod kątem 15° w dół, oderwanie płyty ruchem ramienia, wyciąganie pochylonej, wyprostowanie do poziomu bez dodatkowego silnika | użytkownik |
| 2026-12-24 | Taca zostaje, bo sama płyta trzymana za przód ugięłaby się o 35 do 70 mm | analiza |
| 2026-12-24 | Szczęki łapią przyklejony zaczep, bo pod płytą na stole nie ma miejsca na dolną szczękę | analiza |
| 2026-12-24 | Wymiary X1 i H2D: gabaryty i płyty z danych producenta, wnętrze i drzwi przyjęte | założenie, do zmierzenia |
| 2026-12-25 | Prowadnik kablowy dopasowany do projektu, przewody w modelu wszędzie, gdzie trzeba | użytkownik |
| 2026-12-25 | Krańcówki na prostych przełącznikach badają pozycję ramion | użytkownik |
| 2026-12-25 | Przełącznik weryfikuje pozycję końcową efektora/stołu; „stół” odczytany jako taca chwytaka, sprawdzane 0° i 15° | użytkownik, interpretacja |
| 2026-12-25 | Pozycja kolumny na X z prostego czujnika; czujniki indukcyjne z modernizacji zostały | użytkownik |
| 2026-12-25 | Stół jest wykonany i nie jest modelowany; regały i półki drukowane i skręcane; łączniki w modelu | użytkownik |
| 2026-12-25 | Węzły obrotowe: dolna część z dwóch połówek z gniazdami łożysk, rura podtoczona i oparta na łożyskach, dystans do koła, koło drukowane i przykręcone do górnej części | użytkownik |
| 2026-12-25 | Bez dużego policzka z krzywką; tacę prostuje ostatnie kilkanaście mm posuwu | użytkownik |
| 2026-12-25 | Wszystko, co się da, ma mieć regulację | użytkownik |
| 2026-12-25 | Blachy laserowe z jednego arkusza, dwie grubości tylko przy dużej różnicy | użytkownik |
| 2026-12-25 | Wszystkie blachy 5 mm EN AW-6082-T6; wyjątek to zaczep płyty 1.4310 1 mm | analiza |
| 2026-12-25 | Drukarki 80 mm od krawędzi stołu; liczone od krawędzi do przodu obudowy | użytkownik, interpretacja |
| 2026-12-25 | Ramię po drugiej stronie kolumny niż w v5 | użytkownik |
| 2026-12-25 | Ponowne sprawdzenie przemieszczeń i kolizji w stanie ugiętym przy maksymalnym obciążeniu | użytkownik |
| 2026-12-25 | Prąd posuwu ograniczony do 60 %, bo zablokowany napęd obciąża śrubę prostowania | analiza |
| 2026-12-25 | Wydruk do 180 mm na MK4 i X1 | analiza |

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

### Wersja 4: 20 % wypełnienia, jeden profil, laser, wzorniki

1. **Błąd z v3.** Szyna osi Z leżała na środku boku 80 mm profilu 40×80, a tam nie ma rowka. Nie dało się jej przykręcić nakrętkami młotkowymi, jak zapisano w BOM. Teraz szyna jest przykręcona do gwintów w blasze.
2. **Profil.** 20×40 zastępuje 40×80 i rury 40×20×2 oraz 20×10×1,5. Kolumna z dwóch profili i jednej blachy skręcałaby się o około 8 mm na końcu ramienia przy wyciąganiu 15 N, dlatego blachy są dwie i tworzą zamkniętą skrzynkę.
3. **Wydruki.** Po zejściu z 60–100 % na 20 % wypełnienia nie przeszły: siodło 1,8, końcówka 1,7, wspornik X 1,5, kotwa 1,4, a korpus J1 miał 1,9. Poprawki: kanały Ø3, inne ułożenie na stole, klin we wsporniku X, większa oprawa J1, siodło dalej od kolumny.
4. **Blachy.** Płyta osi Z nie ma już pogłębień, łby śrub chowają się w korpusie J1. Każda blacha to teraz samo cięcie i gwinty.
5. **Wzorniki.** Otwory w profilach powiększone z 5,3 do 6 mm: wiertło prowadzi się w rowku, a luz wybacza trasowanie z papieru. Oba końce wszystkich czterech profili mają ten sam wzornik.
6. **Kontrola plików.** Położenia otworów odczytane z gotowego PDF i pola konturów z DXF zgadzają się z modelem (`sprawdz_wzorniki.py`).

### Wersja 5: chwytak z gumą, pochylenie 15°, X1 i H2D

1. **Szczęki.** Dwie pary stóp z gumą. Zaciskają je sprężyny, więc płyta nie wypadnie po zaniku zasilania; serwo tylko otwiera. Górna szczęka drukowana pękała przy otwieraniu (0,32), jest teraz z blachy 5 mm (3,0).
2. **Pochylenie.** Cały chwytak obraca się w widłach pod J3, a kąt wymusza krzywka na drodze posuwu. Położenie końcowe 15° trzymają oparcia, nie krzywka.
3. **Odrywanie.** Baza i oś Z prowadzą zaczep po łuku wokół tylnej krawędzi płyty, więc płyta nie szura po stole.
4. **Drzwi.** Hak na zębie tacy i ucho klejone do szyby. Ramię nie sięga całego łuku jednym chwytem, więc otwiera w dwóch. Tory znalezione algorytmem RRT i sprawdzone na kolizje (`tory_drzwi.py`).
5. **H2D na podstawie 88 mm.** Niżej otwarte drzwi zaczepiały o górne siodło kolumny.
6. **Regał.** Rowki ze spadkiem 15°, bo szczęki wysunięte są zawsze pochylone. Osobny regał na płyty H2D.
7. **Pasek X** stoi na boku w ceowniku pod blatem, silnik wisi pod dolną płytą wózków na blasze 5 mm. Drukowany wspornik silnika odpadł.
8. **Wzmocnienia.** Cięższy chwytak i większa płyta obniżyły zapasy: siodło 1,87, kołnierz J3 1,66, szczęka dolna 1,51. Po dodaniu kanałów Ø3, grubszym kołnierzu i nośniku z blachy wszystkie mają co najmniej 2,1.
9. **Wysokość wydruku.** Do 190 mm na MK4 i X1, bo pochylona płyta podnosi wydruk pod głowicę.

### Wersja 6: czujniki, przewody, mocniejsze węzły, drukarki przy krawędzi

1. **Układ.** Drukarki stoją 80 mm od krawędzi, więc wszystkie stacje przesunięto do przodu, a ramię jest z lewej strony kolumny. Podstawa pod H2D odpadła.
2. **Węzły.** Dwie połówki, wał z odsadzeniami, dystans i koło przykręcane do górnej części. Rozstaw łożysk J1 zwiększony z 63 do 90 mm po sprawdzeniu ugięć.
3. **Prostowanie.** Śruba M6 i popychacz zamiast krzywki, 16 mm drogi. Krótsza droga wymaga większej siły (130 N zamiast 28 N), dlatego posuw ma przekładnię 5:1.
4. **Czujniki.** Siedem jednakowych mikroprzełączników i dwie PINDY. ESP32 ma za mało wejść, dołożony ekspander MCP23017.
5. **Blachy.** Płyty 10 mm z v5 zastąpione parami płyt 5 mm.
6. **Przemieszczenia policzone od nowa.** W obliczeniach v5 były trzy błędy:
   - mnożnik pełzania 2,5 był użyty też dla krótkotrwałego ładunku, więc część „od ładunku” wyszła za duża,
   - pominięta była podatność mechanizmu, który trzyma kąt tacy, więc ugięcie chwytaka wyszło za małe,
   - zakładka „Ugięcie” przesuwała zespoły schodkowo, bez obrotu, dlatego obraz wyglądał źle.

   Teraz liczą to dwie niezależne metody, a zakładka pokazuje też obroty.
7. **Kolizje w stanie ugiętym.** Pierwszy przebieg pokazał, że tylna krawędź płyty szura po stole MK4, H2D i po półce. Dodane uniesienie całej płyty o 14 mm (H2D 21 mm) po oderwaniu. Po nauczeniu wysokości i z poprawką Z kolizji nie ma, bez nich są: [analiza](analiza.md#kolizje).
8. **Stateczność stołu.** Drukarki bliżej krawędzi gorzej dociskają stół. Przykręcenie stołu jest teraz konieczne.

## Otwarte

- Pomiary 1–18 z [planu](plan.md).
- Oprogramowanie.
