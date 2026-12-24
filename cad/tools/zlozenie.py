#!/usr/bin/env python3
"""Zakładka Build it: kolejność montażu, zakupy i wykonanie części. zlozenie.py KATALOG_PROJEKTU"""
import json,sys
from bom import LACZ,ELEK
def m(add,on,frm,by=None):
    d=dict(add=add,on=on); d['from']=frm
    if by: d['by']=by
    return d
K=[] 
def krok(t,n,*mv,**k): K.append(dict(title=t,note=n,**({'moves':list(mv)} if mv else {}),**k))
krok('Sprawdź stół','Blat 5200×900×32, wierzch 890 mm od podłogi.\nZmierz ugięcie przedniej krawędzi liniałem 2 m: dopuszczalnie 1 mm.\nPrzykręć tył stołu do ściany lub podłogi 4 kątownikami: robot stoi przed nogami, oparcie się o krawędź może przechylić stół.\nPrzód arkuszy na 345 mm od krawędzi blatu.',
 *[m(f'noga_{a}{i}','blat','-z') for i in range(1,5) for a in 'pt'])
krok('Przykręć górną szynę X','Oś szyny 30 mm od przedniej krawędzi, prosto do struny ±0,2 mm.\nOdcinki 3000 i 2000 mm, złącze na x = +500 mm.\nWkładki do drewna M4×10, śruby M4×20.',m('szyna_g1','blat','+z'),m('szyna_g2','blat','+z'))
krok('Przykręć dolną szynę X','Ta sama linia pod blatem, złącze na x = −500 mm.\nOdległość między szynami mierz suwmiarką co 500 mm, zapisz odchyłki.',m('szyna_d1','blat','-z'),m('szyna_d2','blat','-z'))
krok('Zamontuj kotwy i koryta','Kotwa: M8 na wylot przez blat, 2 × M5 w stopie, odbój gumowy M6.\nPrawą kotwę załóż dopiero po nasunięciu wózków.',m('koryto_l','blat','-z'),m('koryto_p','blat','-z'),m('kotwa_l','blat','+z'))
krok('Nasuń wózki na szyny','Nie zsuwaj wózka bez szyny montażowej, wypadną kulki.\n2 wózki na górze i 2 na dole, rozstaw 200 mm.',*[m(f'wozek_{x}','szyna_g1' if x[0]=='g' else 'szyna_d2','+x') for x in('g1','g2','d1','d2')],m('kotwa_p','blat','+z'))
krok('Przykręć płyty X','M4×14 z klejem do gwintów, po 4 na wózek.\nDokręcaj po przejechaniu całej szyny.',m('plyta_g','wozek_g1','+z'),m('plyta_d','wozek_d1','-z'))
krok('Przykręć siodła','M6×110 na wylot przez siodło i płytę, 10 Nm.',m('siodlo_g','plyta_g','+z'),m('siodlo_d','plyta_d','-z'))
krok('Skręć kolumnę na płaskim stole','Czoła profili zlicuj do kątownika, w rdzeniach M6 na 18 mm.\nWsuń nakrętki rowkowe M5: po 15 w przedni i tylny rowek każdego profilu, w rowki od strony blatu po 4 na siodła.\nBlacha z gwintami M4 idzie na przód. M5×10, 4 Nm, od środka ku końcom.\nW tylnej blasze zostaw wolne 8 fasolek na siodła i 4 otwory na szafkę.',m('blacha_kt','siodlo_g','-y'),m('profil_kp','blacha_kt','+x'),m('profil_kt','blacha_kt','+x'),m('blacha_kp','profil_kp','+x'))
krok('Przykręć kolumnę do siodeł','Najpierw górne siodło: M5×50 z boku i M5×25 z tyłu, 4 Nm.\nDolne siodło dokręć na końcu, po przejechaniu całej szyny. Fasolki kasują różnicę grubości blatu ±2,5 mm.\nPion kolumny: 0,5 mm na 1 m.')
krok('Przykręć szynę Z','16 × M4×16 w gwinty blachy, 2,5 Nm, klej do gwintów.\nProstość sprawdź liniałem: 0,1 mm.',m('szyna_z','blacha_kp','+x'))
krok('Załóż wózki i płytę Z','8 × M4×14, łby chowają się potem w korpusie J1.',m('wozek_zd','szyna_z','+z'),m('wozek_zg','szyna_z','+z'),m('plyta_z','wozek_zg','+x'))
krok('Przykręć oprawę nakrętki','2 × M5×30 do płyty Z.\nKołnierz nakrętki od spodu, 2 × M3.',m('oprawa_nakretki','plyta_z','-z'),m('nakretka','oprawa_nakretki','-z'))
krok('Zamontuj śrubę Z','Łożyska 6001 w głowicach, głowice 8 × M6×35 do czół profili.\nWkręć śrubę w nakrętkę, pierścienie Ø12 po obu stronach dolnego łożyska.\nObrót ręką ma być lekki na całym skoku.',m('glowica_zd','profil_kp','-z'),m('loz_zd','glowica_zd','+z','press'),m('sruba_z','nakretka','+z'),m('glowica_zg','profil_kp','+z'),m('loz_zg','glowica_zg','-z','press'))
krok('Podłącz silnik Z','Sprzęgło 5/12 dokręć przez okno głowicy.\n4 × M3×14 od dołu.',m('sprzeglo','sruba_z','+z'),m('silnik_z','glowica_zg','+z'))
krok('Zamontuj napęd X','Wspornik 4 × M5×25, silnik 4 × M5×25 z nakrętkami.\nKoło na wał, dwie rolki na M5×40.',m('wspornik_x','plyta_g','+z'),m('silnik_x','wspornik_x','-y'),m('kolo_x','silnik_x','+y'),m('rolka_x1','wspornik_x','+y'),m('rolka_x2','wspornik_x','+y'))
krok('Załóż pas X','Pas leży zębami do góry, przechodzi pod rolkami i nad kołem.\nW kotwie zazęb koniec z odcinkiem 50 mm, płaskownik na wierzch, 3 × M5.\nNaciągnij koniec siłą ok. 100 N i dokręć.',m('pas_x','blat','+z'))
krok('Złóż węzeł J1','Łożyska 6806 wciśnij w korpus do oporu.\nKorpus do płyty Z: 5 × M5×20.',m('korpus_j1','plyta_z','+x'),m('loz_j1g','korpus_j1','+z','press'),m('loz_j1d','korpus_j1','-z','press'))
krok('Zamontuj napęd J1','Przekładnia pod półką, 4 × M3×14 w fasolkach.\nPas 339-3M-15 załóż przed ramieniem.',m('przekl_j1','korpus_j1','-z'),m('silnik_j1','przekl_j1','-z'),m('kolo_j1m','przekl_j1','+z'))
krok('Złóż ramię L1','Profile wierć według wzorników A4, Ø6.\nPrzed skręceniem wsuń w górny rowek każdego profilu 2 nakrętki M4.\nNasada i końcówka między profilami, 12 × M5×100 na wylot, podkładki Ø15, 4 Nm.\nKoło J1 do nasady 4 × M4×30.\nWał wchodzi w nasadę od dołu, zaciskają go śruby M5.',m('kolo_j1','korpus_j1','+x'),m('nasada_1','kolo_j1','+z'),m('profil_1l','nasada_1','+z'),m('profil_1p','nasada_1','+z'),m('koncowka_1','profil_1l','+z'),m('loz_j2g','koncowka_1','+z','press'),m('loz_j2d','koncowka_1','-z','press'))
krok('Osadź L1 w łożyskach J1','Pierścień Ø30 od dołu, dosuń bez luzu.\nNaciągnij pas: ugięcie 3 mm przy 5 N w połowie.',m('wal_j1','nasada_1','-z'),m('pierscien_j1','wal_j1','-z'),m('pas_j1','kolo_j1','+z'))
krok('Zamontuj napęd J2','Płyta silnika na profilach, 4 × M4×10 w nakrętki rowkowe, oś 190 mm od J1.\nPrzekładnia wisi między profilami. Pas napinasz, przesuwając całą płytę.',m('przekl_j2','profil_1l','-z'),m('plyta_m2','profil_1l','+z'),m('silnik_j2','przekl_j2','-z'),m('kolo_j2m','przekl_j2','+z'))
krok('Złóż ramię L2','Tak samo jak L1, końcówka ma gniazda 6804.',m('kolo_j2','koncowka_1','+x'),m('nasada_2','kolo_j2','+z'),m('profil_2l','nasada_2','+z'),m('profil_2p','nasada_2','+z'),m('koncowka_2','profil_2l','+z'),m('loz_j3g','koncowka_2','+z','press'),m('loz_j3d','koncowka_2','-z','press'))
krok('Osadź L2 w łożyskach J2','Pas 435-3M-15, naciąg jak w J1.',m('wal_j2','nasada_2','-z'),m('pierscien_j2','wal_j2','-z'),m('pas_j2','kolo_j2','+z'))
krok('Zamontuj J3','Wał Ø20 od góry przez łożyska w kołnierz, zacisk kołnierza M4 dociągnij.\nKoło J3: 2 × M4×16 w gwinty wału, nie dłuższe, środkiem idą przewody.\nPłyta silnika: oś 170 mm od J2, pas GT2 400 mm napinasz, przesuwając płytę.',m('silnik_j3','profil_2l','-z'),m('plyta_m3','profil_2l','+z'),m('kolo_j3m','silnik_j3','+z'),m('kolnierz','koncowka_2','+x'),m('wal_j3','kolnierz','+z'),m('kolo_j3','wal_j3','+z'),m('pas_j3','kolo_j3','+z'))
krok('Złóż podajnik','Belka: 4 × M4×8 od spodu w nakrętki rowkowe. Zęby tacy: 4 × M4×16 z boku.\nSzyna MGN12: 12 × M3×8 w nakrętki w rowku od strony pasa, prosto z belką.\nNapinacz: 2 × M6×16 w czoło belki. Pas GT2 zaciśnij w zabieraku.',m('korpus','kolnierz','+x'),m('belka','korpus','+y'),m('taca_l','korpus','+y'),m('taca_p','korpus','+y'),m('szyna_u','belka','+y'),m('wozek_u','szyna_u','+y'),m('zabierak','wozek_u','+y'),m('kolek_1','zabierak','+z','press'),m('kolek_2','zabierak','+z','press'),m('pinda','zabierak','+z'),m('silnik_u','korpus','+x'),m('kolo_um','silnik_u','-x'),m('napinacz','belka','+y'),m('rolka_u','napinacz','-x'),m('pas_u','kolo_um','-x'))
krok('Powieś szafkę elektroniki','4 × M5×16 przez tylną blachę do rowków kolumny.\nPrzewody J2, J3 i podajnika prowadź przez wały drążone, z zapasem na ±170°.',m('szafka','blacha_kt','-x'))
krok('Ustaw drukarki, regał i półki','Drukarki x = −1950, −1400, −850, −300 mm od środka stołu.\nPrzód arkuszy na 345 mm od krawędzi, spód arkusza 88 mm nad blatem.\nRegał x = 700 mm, półki x = 1150, 1450, 1750, 2050 mm od środka stołu.',*[m(f'mk4_{i}','blat','+z') for i in range(1,5)],m('regal_l','blat','+z'),m('regal_p','blat','+z'),m('regal_d','regal_l','+z'),m('regal_g','regal_l','+z'),*[m(f'polka_{i}','blat','+z') for i in range(1,5)])
A=[]
P={'m1':'mk4_1','m2':'mk4_2','m4':'mk4_4','p4':'polka_4','r':'zabierak'}
for t in ('r','m1','m2','m4','r1','r2','r3','r4','r5','r6','r7','p4'):
    A+=[m(f'arkusz_{t}',P.get(t,'regal_l'),'-y' if t in('r1','r2','r3','r4','r5','r6','r7') else '+z'),m(f'stopka_{t}',f'arkusz_{t}','-y' if t!='r' else '+z'),m(f'nakladka_{t}',f'stopka_{t}','+z')]
krok('Sklej arkusze ze stopkami','Zmatowić pas 11 mm z przodu arkusza, odtłuścić, wywiercić 2 × Ø3,2 według nakładki.\nKlej epoksydowy 120 °C, spód otworów zakleić taśmą, 24 h pod dociskiem.\nPod arkuszem nic nie może wystawać.',*A,m('wydruk_p4','arkusz_p4','+z'),m('wydruk_r','arkusz_r','+z'))
krok('Sprawdź mechanikę bez prądu','Przesuń ręką X na całej długości: brak zacięć na złączach szyn.\nPodnieś i opuść Z śrubą na pełny skok.\nObróć J1, J2, J3 do zderzaków programowych i sprawdź przewody.\nDopiero potem dokręć dolne siodło.\nStępij krawędzie blach i profili.')
krok('Pierwsze uruchomienie z napędami','Obudowa zasilacza zamknięta, oba przyciski bezpieczeństwa sprawdzone.\nOznacz strefę ruchu: cała długość stołu i 0,8 m przed krawędzią.\nZacznij od 100 mm/s i małych prądów silników, bez arkusza i bez ludzi w strefie.\nOdłącz zasilanie przy załadowanym ramieniu: oś Z ma stać. Jeśli opada, potrzebny jest hamulec albo druga nakrętka.')
def main(kat):
    buy=[{'name':n,'count':s,**({'note':g[0].upper()+g[1:]} if g else {})} for p,n,s,g in LACZ]+[{'name':n,'count':s,**({'note':g[0].upper()+g[1:]} if g else {})} for p,n,s,g,z in ELEK]
    buy=[{'name':'Filament {material}','parts':DR,'note':'Około {grams as mass}, części: {parts}','inputs':['material = PETG or ASA']},
      {'name':'Blacha {material}, 10 mm','parts':['plyta_x.part','plyta_z.part'],'note':'Cięcie laserem z plików DXF, potem gwinty M5 i M4'},
      {'name':'Blacha {material}, 5 mm','parts':['blacha_kolumny.part','plyta_silnika.part','zab_tacy.part'],'note':'Cięcie laserem z plików DXF, potem gwinty M4'},
      {'name':'Profil {material} 20×40 rowek 6','parts':['profil.part','profil_ramienia.part'],'note':'Jedyny przekrój, razem 4,05 m: 2 × 1060, 4 × 394 i 1 × 352 mm. Zamówić 4,2 m'},
      {'name':'Rura precyzyjna Ø30/20 i Ø20/12','parts':['piasta.part'],'note':'0,3 m Ø30/20 i 0,15 m Ø20/12, tolerancja h7'}]+buy
    t={'title':'Build it','about':'Zakupy, wykonanie i montaż','show':'build','format':'3.154','buy':buy,
     'tools':['Klucze imbusowe 2–6 mm, 2,5 mm długi 60 mm','Klucz dynamometryczny 2–20 Nm','Wiertarka i wiertła 3,3 / 4,2 / 5 / 6 / 9 mm, gwintowniki M4, M5, M6','Przymiar i struna 6 m','Suwmiarka','Poziomica','Lutownica do wkładek'],
     'inputs':['main.l1 = 320 mm','main.l2 = 320 mm','main.h_blatu = 890 mm'],'flexible':['pas_x','pas_j1','pas_j2','pas_j3','pas_u']+['arkusz_'+x for x in('m1','m2','m4','r','p4')],
     'steps':K,'making':[{'parts':['profil_ramienia.part'],'steps':[{'title':'Wywierć 12 otworów Ø6 na wylot','note':'Naklej wzornik A4 na oba końce, zakładka CZOŁO do uciętego końca.\nWiertarka stołowa, rowek prowadzi wiertło.\nCztery takie same profile.','do':[{'tool':'drill','on':'dol'},{'tool':'drill','on':'gora'}]}]}]}
    json.dump(t,open(kat+'/build_it.tab.txt','w'),ensure_ascii=False,indent=1)
DR=[x+'.part' for x in 'siodlo glowica_z_gora glowica_z_dol wspornik_x kotwa_pasa szafka korpus_j1 oprawa_nakretki nasada koncowka kolo_duze kolo_j3 kolnierz_j3 korpus_podajnika zabierak napinacz stopka'.split()]
main(sys.argv[1])
