# Koncept v2: SCARA na szynie

![Przekrój](przekroj.svg)

## Ruch ±400 mm: wykonalny

Kolumna stoi przed krawędzią blatu i jeździ razem z bazą, dlatego wózek Z mija blat bez przeszkód. Warunki:

1. **Kolumna 1000 mm**, od −400 do +600 mm względem prowadnic. Narzędzie wisi 100 mm niżej niż wózek Z.
2. **Pod krawędzią min. 450 mm wolnego miejsca** na całej długości przejazdu.
3. **Nogi i wzmocnienia stołu min. 100 mm w głąb** od przedniej krawędzi, inaczej zatrzymają dolny wózek.
4. **Poziom blatu ramię mija przed krawędzią**, ustawione wzdłuż szyny. Z arkuszem zajmuje pas 290 mm przed stołem i około 920 mm wzdłuż szyny.
5. Śruby Z z MK3 (320 mm) są za krótkie. Potrzebna jest nowa prowadnica i śruba.

Pod blatem ramię może sięgać w głąb tylko tam, gdzie nie ma nóg ani półek.

## Budowa

| Zespół | Rozwiązanie |
|---|---|
| Szyny | HGR15 na blacie i pod blatem, po 2 wózki HGH15CA. Zacisk C obejmuje krawędź |
| Dolne wózki | sztywne w poziomie, sprężyste w pionie, bo grubość blatu na 5 m nie jest stała |
| Napęd X | nieruchomy pas HTD5M, silnik NEMA23 z enkoderem na wózku |
| Kolumna Z | profil 40×80, szyna HGR15 1000 mm, śruba Tr12×3 (samohamowna), silnik MK3 |
| J1, J2 | 40:1: pasek zamknięty 16T→64T, potem 16T → drukowane koło 160T, silniki MK3 |
| J3 | 5:1, silnik MK3 |
| Człony | rura alu 40×40×2, 320 mm między osiami, drukowane głowice przegubów |
| Narzędzie | dwa czopy w stopce arkusza, zatrzask na serwie, PINDA wykrywa arkusz |

Drukowane człony 320 mm nie mieszczą się na stole MK4, stąd rury.

## Wymiana arkusza

1. Druk skończony, stół w Y210, głowica min. 30 mm nad wydrukiem.
2. Baza ustawia J1 na środku drukarki. Czopy wchodzą w stopkę.
3. Z unosi przód arkusza o 8 mm (zmierzone 18 N).
4. Ramię wyciąga arkusz prosto do siebie (zmierzone 15 N).
5. Baza jedzie na koniec stołu, ramię odkłada arkusz na wolne miejsce.
6. Ramię bierze czysty arkusz i wsuwa go nad stołem drukarki, bez kontaktu z magnesami. Z opuszcza go na kołki.

W wersji 1 arkusz wyciągał stół drukarki. Przy zmierzonych 15 N i przełożeniu 40:1 robi to samo ramię, więc nie są potrzebne dodatkowe pliki G-code.

## Ustawienie na stole

| Wymiar | Wartość |
|---|---|
| Krawędź blatu → przód arkusza w Y210 | **min. 345 mm** (miejsce na wyciągnięty arkusz) |
| Głębokość blatu | min. około 900 mm |
| 4 drukarki co 550 mm | 2200 mm |
| Zostaje na wydruki i czyste arkusze | 2800 mm, na rysunku 4 miejsca + stos |

## Wyniki obliczeń

Założenia: silnik MK3 0,20 Nm, masy szacunkowe, blat 40 mm, wymiary arkusza i stołu MK4 niezmierzone. Pełny wynik: [obliczenia.txt](obliczenia.txt).

| Wielkość | Wynik |
|---|---|
| Wyciąganie 15 N: moment na J2 | do 4,7 Nm z 7,2 Nm, zapas 1,5× |
| Moment gnący na J1, 600 mm w głąb | 19,5 Nm |
| Ugięcie rur w środku arkusza | 0,7 mm |
| J1 przy 1 rad/s² | zapas 5,4× |
| Obciążenie wózka szyny | około 170 N z 23 470 N ([Hiwin](https://hiwin.com/wp-content/uploads/Linear_Guideway-E.pdf)) |
| Luz 0,02 mm na szynach | 0,22 mm na końcu ramienia |
| Masa ruchoma na X | około 14 kg |
| Przejazd 5 m przy 0,3 m/s | 17 s |
| Pełny ruch Z 800 mm przy 30 mm/s | 27 s |

Nośność prowadnic jest z dużym zapasem. O dokładności zdecydują sztywność i prostoliniowość blatu, których obliczenia nie obejmują. Kolizje sprawdzono tylko w rzucie z góry.

**Masa arkusza:** 100 g odpowiadałoby stali o grubości 0,21 mm. Przy 0,5–0,8 mm wychodzi 240–385 g. Do obliczeń przyjęto 390 g; różnica to najwyżej 2,4 Nm na J1 i nie zmienia konstrukcji.

## Ryzyka

1. **Blat.** Skręcanie i nierówność na 5 m przenoszą się wprost na narzędzie. Podparcie co najwyżej co 1 m i pomiar prostoliniowości przed zakupem szyn.
2. **Drgania.** Ruch 14 kg po wspólnym blacie może być widoczny na trwających wydrukach. Małe przyspieszenia i test na wydruku próbnym.
3. **Bezpieczeństwo ludzi.** Kolumna przejeżdża przed stołem, tam gdzie stoi operator. Potrzebne: wyłączniki awaryjne na obu końcach, zderzaki, ograniczenie prędkości i blokada ruchu, gdy ktoś stoi w strefie.
4. **Moment silników MK3** jest założony. Minimum: 0,13 Nm dla J2 i 0,11 Nm dla Z przy prędkości roboczej.
5. **Stopka** nie może zahaczać o LCD ani głowicę, gdy stół jest w Y−4.
6. **Druk bez arkusza.** Start dopiero po potwierdzeniu, że arkusz leży na miejscu.
