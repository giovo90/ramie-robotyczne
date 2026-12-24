# Koncept

## Wybór kinematyki

| | SCARA | Przegubowe 6-osiowe | Kartezjańskie |
|---|---|---|---|
| Ciężar ładunku | przenoszą łożyska i kolumna | trzymają silniki barku i łokcia | przenoszą prowadnice |
| Silniki z jednego zestawu MK3 (5) | wystarczają | za mało, potrzeba min. 6 | wystarczają |
| Napęd | przełożenie 10:1, jeden stopień paska | bark około 110:1 przy zapasie 2× | bez przełożeń |
| Oś Z z MK3 | użyta wprost | nieużyteczna | użyta wprost |
| Uniwersalność | wysoka dla pracy od góry i z boku | pełna | ograniczona do ramy |

**Wybór: SCARA.** Ograniczenie: narzędzie nie pochyla się. Piątą oś (pochylenie) można dodać za J3 z silnika i Einsy z drugiego zestawu.

## Budowa

![Przekrój](przekroj.svg)

| Zespół | Rozwiązanie |
|---|---|
| Kolumna Z | 4 pręty 8×320, 2 silniki ze śrubą Tr8×8, drukowany wózek z 8× LM8UU (rozstaw 90 mm) |
| J1, J2 | 16T → drukowane koło 160T (ø102 mm), otwarty pasek GT2 z końcami zaciśniętymi w kole, 2 łożyska na oś |
| J3 | 16T → 80T, konstrukcja jak wyżej |
| Człony | skrzynkowe 50×60 mm, ścianka 4 mm, PETG, 200 mm między osiami |
| Złącze narzędzia | drukowane, 2 kołki + śruba, przewód serwa i czujnika |
| Narzędzie 1 | dwa czopy 40 mm wchodzące w stopkę arkusza, zatrzask na serwie, PINDA wykrywa stal arkusza |
| Narzędzie 2 | chwytak równoległy na serwie do zadań ogólnych |
| Stopka | drukowana listwa na przedniej krawędzi każdego arkusza |

Zakres przegubów w sekwencji: J1 −108…30°, J2 26…139°, J3 −70…−13°. Koło z zaciśniętym paskiem pozwala na mniej niż pełny obrót, co wystarcza.

## Wymiana arkusza

Przy ściąganiu pracuje oś Y drukarki, nie ramię. Prawie wyprostowane ramię tylko trzyma arkusz.

1. Druk skończony, głowica min. 30 mm nad wydrukiem, stół w Y210.
2. Czopy wchodzą w stopkę, zatrzask się zamyka, PINDA potwierdza arkusz.
3. Z unosi przód o około 8 mm.
4. Stół odjeżdża do Y−4. Pod arkuszem zostaje około 27 mm zakładki.
5. Z unosi arkusz, ramię cofa się do r = 250 mm, obraca się w lewo i odkłada arkusz na stojak.
6. Ramię bierze czysty arkusz z prawego stojaka i ustawia go nad stołem.
7. Stół wraca do Y210, Z opuszcza arkusz na kołki i magnesy.

Dlaczego tak: przy 30 N i r = 390 mm łokieć potrzebuje 1,3 Nm z dostępnych 1,9 Nm. Gdyby ramię ciągnęło samo, przy r = 200 mm potrzebowałoby 5,2 Nm.

Wersja startowa robi 1 wymianę. Kolejne wymagają następnych miejsc na arkusze z wydrukiem.

## Wyniki obliczeń

Założenia: 0,20 Nm na silnik, masy szacunkowe, wymiary MK4 z `mk4-print-remover`. Pełny wynik: [obliczenia.txt](obliczenia.txt).

| Wielkość | Wynik |
|---|---|
| Moment na J1 i J2 | 1,9 Nm |
| Zapas J1 przy 2 rad/s² i pełnym wysięgu | 2,2× |
| Siła boczna na nadgarstku przy 400 mm | 4,7 N |
| Ugięcie w środku arkusza z wydrukiem 0,5 kg | około 2,4 mm |
| Ugięcie przy odrywaniu 30 N | około 6 mm |
| Obciążenie LM8UU przy odrywaniu | 83 N z 274 N ([nośność](https://www.tuli.si/media/custom/upload/LMK-UU-Linear-Bearings.pdf)) |
| Udźwig windy | 19–24 kg przy masie 3,4 kg |
| Odchyłka przy 50% obciążenia silnika, r = 400 | 0,4 mm + luzy |
| Najmniejszy odstęp od głowicy / kolumny | 32 mm / 17 mm |
| Zajęte miejsce z drukarką | około 1,15 × 1,15 m |

Ugięcia nie obejmują luzu łożysk, połączeń śrubowych ani pełzania PETG. Kolizje sprawdzono tylko w rzucie z góry.

## Ryzyka

1. **Siła odrywania arkusza od magnesów** jest nieznana. Powyżej 30 N koncept wymaga zmiany.
2. **Detekcja kolizji MK4** może zadziałać, gdy stół wysuwa się spod trzymanego arkusza. Trzeba ją wyłączyć albo sprawdzić przy małej prędkości.
3. **Opadanie Z po zaniku zasilania:** 8–15 mNm na silnik, rząd momentu zaczepowego. Prawdopodobnie potrzebna sprężyna lub przeciwwaga.
4. **Kolumna musi być przykręcona** do płyty. Wolnostojąca podstawa 280 mm wymagałaby około 22 kg balastu.
5. **Druk bez arkusza** może uszkodzić stół. Kolejny druk startuje dopiero po potwierdzeniu, że arkusz leży na miejscu.
6. **Stopka** nie może zahaczać o LCD ani głowicę w Y−4.
