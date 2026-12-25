#!/usr/bin/env python3
"""Zakładka Build it: kolejność montażu, zakupy i wykonanie części. zlozenie.py KATALOG_PROJEKTU built.json
Śruby i przewody biorą się z zlaczne.py i kable.py, kierunek wkręcania liczy się z położenia części w modelu."""
import json,sys
import numpy as np
from bom import LACZ,ELEK
from robot import Robot
import zlaczne,kable
from zloz import STACJE
KAT,BUILT=sys.argv[1:3]; R=Robot(BUILT,KAT+'/main.asm.txt')
OSI={'x':(1,0,0),'y':(0,1,0),'z':(0,0,1)}; UZYTE=set()
def kier(nad,k):
    """Kierunek k ('+x') z układu części nad w układzie złożenia"""
    v=R.M0[nad][:3,:3]@(np.array(OSI[k[1]],float)*(1 if k[0]=='+' else -1)); v=[round(float(x),4)+0. for x in v]
    for n,o in OSI.items():
        for s,z in(('+',1),('-',-1)):
            if max(abs(a-z*b) for a,b in zip(v,o))<1e-3: return s+n
    return v
def m(add,on,frm,by=None):
    UZYTE.add(add); UZYTE.add(on); d=dict(add=add,on=on); d['from']=frm
    if by: d['by']=by
    return d
PRZEC={'+':'-','-':'+'}
def sr(*klucze,tylko=None):
    """Śruby z tabeli zlaczne.py: wszystkie egzemplarze grupy"""
    out=[]
    for k in klucze:
        t=next(t for t in zlaczne.T if t['k']=='zl_'+k); na=zlaczne.cele(t)
        for i,n in enumerate(na):
            if tylko and n not in tylko: continue
            b=t['k'] if len(na)==1 else f"{t['k']}_{i+1}"; out.append(m(b,n,kier(n,PRZEC[t['kier'][0]]+t['kier'][1]),'screw'))
    return out
def kab(*n): return [m('k_'+a,next(k[1] for k in kable.K if k[0]==a),'-y') for a in n]
def m_(add,on,k,by=None,wzgl=None): return m(add,on,kier(wzgl or on,k),by)     # kierunek w układzie części
ZN=lambda n:f"{STACJE[n]['x']:+d}".replace('-','−')
POZ=f"Środki od środka stołu w mm: MK4 {ZN('mk4_1')} i {ZN('mk4_2')}, X1 {ZN('x1')}, H2D {ZN('h2d')}, regały {ZN('regal')} i {ZN('regal_h')}, półki {', '.join(ZN(f'polka_{i}') for i in range(1,5))}.\n"
K=[]
def krok(t,n,*mv,**k):
    l=[x for a in mv for x in(a if isinstance(a,list) else [a])]; K.append(dict(title=t,note=n,**({'moves':l} if l else {}),**k))
krok('Sprawdź stół','Blat 5200 × 900 × 32 mm, wierzch 890 mm od podłogi.\nZmierz ugięcie przedniej krawędzi liniałem 2 m: dopuszczalnie 1 mm.\nPrzykręć tył stołu do ściany lub podłogi 4 kątownikami: robot stoi przed nogami i może przechylić stół.',show=['szyna_g1'])
krok('Przykręć górną szynę X','Oś szyny 30 mm od przedniej krawędzi, prosto do struny ±0,2 mm.\nOdcinki 3000 i 2000 mm, złącze na x = +500 mm od środka stołu.\nWkładki do drewna M4×10 co 60 mm, potem śruby M4×20.',[dict(on='szyna_g1',up='+z')],m('szyna_g2','szyna_g1','+x'),sr('szyna_3000',tylko=['szyna_g1']),sr('szyna_2000',tylko=['szyna_g2']))
krok('Przykręć dolną szynę X','Ta sama linia pod blatem, złącze na x = −500 mm.\nOdległość między szynami zmierz suwmiarką co 500 mm i zapisz odchyłki.',m('szyna_d2','szyna_g1','-z'),m('szyna_d1','szyna_d2','-x'),sr('szyna_3000',tylko=['szyna_d2']),sr('szyna_2000',tylko=['szyna_d1']))
krok('Zamontuj ceownik pasa i lewą kotwę','Ceownik 2 × 2500 mm pod przednią krawędzią, wkręty 3,5×16 co 250 mm, środek pasa 6 mm od krawędzi blatu.\nOtwory kotwy według wzornika A4 przykładanego od spodu.\nM8 na wylot przez blat, 2 × M5 w stopie, odbój M6.\nPrawą kotwę załóż dopiero po nasunięciu wózków.',m('listwa_l','szyna_d2','-z'),m('listwa_p','listwa_l','+x'),m('kotwa_l','szyna_d2','-z'),sr('kotwa_m8','kotwa_m5',tylko=['kotwa_l']))
krok('Powieś koryto prowadnika','10 wieszaków, dwa wkręty 4×25 na każdy.\nLewa połowa wisi 20 mm wyżej od prawej, tak ma być.\nKoryto przyklej taśmą dwustronną lub opaskami do wieszaków.',[m(f'wieszak_{i}','szyna_d2','-z') for i in range(1,11)],sr('wieszak'),m('koryto_l','wieszak_1','-x'),m('koryto_p','wieszak_10','+x'))
krok('Nasuń wózki na szyny','Nie zsuwaj wózka bez szyny montażowej, wypadną kulki.\nDwa wózki na górze i dwa na dole, rozstaw 200 mm.',*[m(f'wozek_{x}','szyna_g1' if x[0]=='g' else 'szyna_d2','+x') for x in('g1','g2','d1','d2')],m('kotwa_p','szyna_d1','-z'),sr('kotwa_m8','kotwa_m5',tylko=['kotwa_p']))
krok('Przykręć płyty X','Na górze i na dole po dwie jednakowe płyty 5 mm, jedna na drugiej.\nM4×14 z klejem do gwintów i podkładką, po 4 na wózek.\nDokręć po przejechaniu całej szyny, otwory Ø5 pozwalają ustawić płytę prostopadle do szyny.',m('plyta_g','wozek_g1','+z'),m('plyta_g2','plyta_g','+z'),sr('wozki_x'),m('plyta_d','wozek_d1','-z'),m('plyta_d2','plyta_d','-z'),sr('wozki_xd'))
krok('Przykręć siodła','Na górze 3 × M6×110 i 3 × M6×55 (obniżony tył), 8 Nm.\nNa dole 6 × M6×120. Płyta silnika X leży na dolnych płytach pod tymi samymi śrubami.',m('siodlo_g','plyta_g2','+z'),sr('siodlo_g','siodlo_gt'),m('plyta_mx','plyta_d2','-y'),m('siodlo_d','plyta_mx','-z'),sr('siodlo_d'))
krok('Skręć kolumnę na płaskim stole','Czoła profili zlicuj do kątownika, w rdzeniach gwinty M6 na 18 mm.\nPrzedtem wsuń nakrętki rowkowe M5: do obu blach i do siodeł.\nBlacha z gwintami M4 idzie na przód. M5×10, 4 Nm, od środka ku końcom.\nW tylnej blasze zostają wolne fasolki siodeł i otwory szafki.',m('blacha_kt','siodlo_g','-x'),m('profil_kp','blacha_kt','-x'),m('profil_kt','blacha_kt','-x'),m('blacha_kp','profil_kp','-x'),sr('blacha_p','blacha_t'))
krok('Przykręć kolumnę do siodeł','Najpierw górne siodło: 4 × M5×50 z boku i 4 × M5×25 z tyłu, 4 Nm.\nDolne siodło dokręć na końcu, po przejechaniu całej szyny.\nFasolki kasują różnicę grubości blatu ±2,5 mm i służą do pionowania: 0,5 mm na 1 m.',sr('kolumna_bok','kolumna_tyl'))
krok('Przykręć szynę Z','16 × M4×14 w gwinty blachy, 2,5 Nm, klej do gwintów.\nProstość sprawdź liniałem: 0,1 mm.',m('szyna_z','blacha_kp','-x'),sr('szyna_z'))
krok('Załóż wózki i płyty Z','Dwie płyty 5 mm, jedna na drugiej.\n8 × M4×14 z podkładką, łby chowają się potem w korpusie J1.',m('wozek_zd','szyna_z','+z'),m('wozek_zg','szyna_z','+z'),m('plyta_z','wozek_zg','-x'),m('plyta_z2','plyta_z','-x'),sr('wozki_z'))
krok('Przykręć oprawę nakrętki','3 × M5×25 do płyt Z.\nKołnierz nakrętki rozwierć na Ø4,5 i przykręć 2 × M4×20.',m('oprawa_nakretki','plyta_z','-y'),sr('oprawa'),m('nakretka','oprawa_nakretki','-z'),sr('nakretka'))
krok('Zamontuj śrubę Z','Łożyska 6001 w głowicach, głowice 8 × M6×35 do czół profili.\nWkręć śrubę w nakrętkę, pierścienie Ø12 po obu stronach dolnego łożyska.\nObrót ręką ma być lekki na całym skoku.',m('glowica_zd','profil_kp','-z'),sr('glowica_d'),m('loz_zd','glowica_zd','+z','press'),m('sruba_z','nakretka','+z'),m('glowica_zg','profil_kp','+z'),sr('glowica_g'),m('loz_zg','glowica_zg','+z','press'))
krok('Podłącz silnik Z','Sprzęgło 5/12 dokręć przez okno głowicy.\n4 × M3×14 od dołu.',m('sprzeglo','sruba_z','+z'),m('silnik_z','glowica_zg','+z'),sr('silnik_z'))
krok('Zamontuj napęd X','Silnik od spodu, 4 × M5×20 z łbem stożkowym od góry: nad łbami biegnie pas.\nKoło na wał, dwie rolki na M5×25 w gwintach płyty, tulejka 4 mm pod rolką.',m('silnik_x','plyta_mx','-z'),sr('silnik_x'),m('kolo_x','silnik_x','+z'),m('rolka_x1','plyta_mx','+z'),m('rolka_x2','plyta_mx','+z'),sr('rolki_x'))
krok('Załóż pas X','Pas stoi na boku w ceowniku, przy silniku wychodzi między rolki i obejmuje koło.\nW kotwie zazęb koniec z odcinkiem 50 mm, płaskownik dociśnij od przodu 3 × M5×20.\nNaciągnij koniec siłą 60 do 80 N i dokręć.',m('pas_x','listwa_l','-z'),sr('kotwa_docisk'))
krok('Osadź wał J1 w korpusie','Tylna połówka korpusu na płytę Z.\nŁożyska 6806 wciśnij na wał z obu końców do oporu o grubszy środek.\nWał z łożyskami połóż w gniazdach, załóż przednią połówkę.\n6 × M6×120 z podkładką Ø18, na krzyż, 6 Nm. Wał ma się obracać lekko.',m('korpus_j1','plyta_z2','-x'),m('loz_j1g','wal_j1','+z','press'),m('loz_j1d','wal_j1','-z','press'),m('wal_j1','korpus_j1','-x'),m('pokrywa_j1','korpus_j1','-x'),sr('korpus_j1'))
krok('Zamontuj napęd J1','Przekładnia pod płytą, 4 × M3×10.\nPłyta na półce korpusu, 4 × M5×25 w fasolkach, na razie luźno.',m('plyta_m1','korpus_j1','+z'),sr('plyta_m1'),m('przekl_j1','plyta_m1','-z'),sr('przekl_j1'),m('silnik_j1','przekl_j1','-z'),m('kolo_j1m','przekl_j1','+z'))
krok('Załóż koło i nasadę J1','Koło przykręć do nasady od spodu, 4 × M4×25, krzywka krańcówki w dół.\nNa wał dystans 5 mm: opiera się tylko o bieżnię wewnętrzną łożyska.\nLuz skasuj podkładkami DIN 988 między dystansem a kołem.\nPas 339-3M-15 załóż razem z kołem.',m('dystans_j1','wal_j1','+z'),m('kolo_j1','nasada_1',kier('nasada_1','-z')),sr('kolo_duze',tylko=['kolo_j1']),m('nasada_1','wal_j1','+z'),m('pas_j1','kolo_j1','+z'))
krok('Złóż końcówkę L1 z wałem J2','Łożyska 6806 na wał J2 do oporu o grubszy środek.\nZamknij je między dwiema połówkami końcówki. Szczelina 0,2 mm ma zostać, zaciśnie ją dopiero 6 śrub ramienia.',m('loz_j2g','wal_j2','+z','press'),m('loz_j2d','wal_j2','-z','press'),m_('wal_j2','koncowka_1l','-y',wzgl='nasada_1'),m_('koncowka_1p','koncowka_1l','-y',wzgl='nasada_1'))
krok('Złóż ramię L1','Profile wierć według wzorników A4, Ø6 na wylot.\nPrzed skręceniem wsuń w górny rowek każdego profilu 2 nakrętki M4.\n12 × M5×100 na wylot, podkładki Ø15, 4 Nm. Śruby nasady zaciskają wał J1, śruby końcówki łożyska J2.\nNaciągnij pas J1: przesuń płytę silnika, ugięcie 3 mm przy 5 N w połowie.',m_('koncowka_1l','nasada_1','+x'),m('profil_1l','nasada_1','+z'),m_('profil_1p','nasada_1','-y'),sr('nasada',tylko=['nasada_1']),sr('koncowka',tylko=['koncowka_1l']))
krok('Zamontuj napęd J2','Płyta silnika na profilach, 4 × M4×10 w nakrętki rowkowe, oś 190 mm od J1.\nPrzekładnia wisi między profilami, 4 × M3×8 z niskim łbem.',m_('plyta_m2','profil_1l','+z',wzgl='nasada_1'),sr('plyta_m',tylko=['plyta_m2']),m('przekl_j2','plyta_m2','-z'),sr('silnik_m',tylko=['plyta_m2']),m('silnik_j2','przekl_j2','-z'),m('kolo_j2m','przekl_j2','+z'))
krok('Załóż koło i nasadę J2','Tak samo jak J1: dystans, koło przykręcone do nasady 4 × M4×25, pas 435-3M-15.\nPas napinasz, przesuwając płytę silnika w rowkach.',m('dystans_j2','wal_j2','+z'),m('kolo_j2','nasada_2','-z'),sr('kolo_duze',tylko=['kolo_j2']),m('nasada_2','wal_j2','+z'),m('pas_j2','kolo_j2','+z'))
krok('Złóż końcówkę L2 z wałem J3','Łożyska 6804 na wał J3 do oporu o grubszy środek, wał między połówki końcówki.',m('loz_j3g','wal_j3','+z','press'),m('loz_j3d','wal_j3','-z','press'),m_('wal_j3','koncowka_2l','-y',wzgl='nasada_2'),m_('koncowka_2p','koncowka_2l','-y',wzgl='nasada_2'))
krok('Złóż ramię L2','Tak samo jak L1, 12 × M5×100.',m_('koncowka_2l','nasada_2','+x'),m_('profil_2l','nasada_2','+y'),m_('profil_2p','nasada_2','-y'),sr('nasada',tylko=['nasada_2']),sr('koncowka',tylko=['koncowka_2l']))
krok('Zamontuj napęd J3','Koło J3 przykręć do piasty od spodu, 4 × M4×20.\nDystans 5 mm na wał, potem piasta z kołem, zacisk M4×35.\nPłyta silnika: oś 170 mm od J2. Pas GT2 400 mm napinasz, przesuwając płytę.',m('silnik_j3','plyta_m3','-z'),sr('silnik_m',tylko=['plyta_m3']),m('kolo_j3m','silnik_j3','+z'),m_('plyta_m3','profil_2l','+z',wzgl='nasada_2'),sr('plyta_m',tylko=['plyta_m3']),m('dystans_j3','wal_j3','+z'),m('kolo_j3','piasta_j3','-z'),sr('kolo_j3'),m('piasta_j3','wal_j3','+z'),sr('piasta_j3'),m('pas_j3','kolo_j3','+z'))
krok('Przykręć kołnierz i widły','Kołnierz na dolny koniec wału J3 do oporu, zacisk M4×30.\nWidły 4 × M6×25 przez kołnierz, 6 Nm.\nDwie śruby M6×45 kąta 15° wkręć w tylne wkładki wideł.',m('kolnierz','wal_j3','-z'),sr('kolnierz'),m('widelki','kolnierz','-z'),sr('widelki','opor15'))
krok('Złóż korpus chwytaka z belką','Belka: 4 × M4×14 od spodu w nakrętki rowkowe.\nSzyna MGN12: 12 × M3×10 w nakrętki w rowku, prosto z belką, potem wózek.\nZęby tacy: 4 × M4×14 z boku, haki w dół. Otwory 4,8 pozwalają wyrównać ich wysokość.\nPrzekładnia posuwu: 4 × M3×10 w fasolkach.',m_('belka','korpus','+x'),sr('belka'),m_('szyna_u','belka','+z',wzgl='korpus'),sr('szyna_u'),m_('wozek_u','szyna_u','+x',wzgl='korpus'),m_('przekl_u','korpus','-y'),sr('przekl_u'),m_('silnik_u','przekl_u','-y',wzgl='korpus'),m_('kolo_um','przekl_u','+y',wzgl='korpus'),m_('taca_l','korpus','+x'),m_('taca_p','korpus','+x'),sr('taca_l','taca_p'),m_('rolka_u','napinacz','-z',wzgl='korpus'),sr('rolka_u'),m_('napinacz','belka','+x',wzgl='korpus'),sr('napinacz'))
krok('Zawieś chwytak na osi','Tulejki 10/12 w ucho korpusu, korpus między policzki.\nPoliczki 6 × M5×16 do wideł, klocek ze śrubą prostowania M6×45 na lewym policzku.\nOś Ø10 przez oba policzki, pierścienie na końcach.\nChwytak ma opadać na śruby 15° pod własnym ciężarem.',m('korpus','widelki','-y'),m_('klocek','policzek_l','-y',wzgl='widelki'),sr('klocek','zderzak'),m_('policzek_l','widelki','+y'),sr('policzek_l'),m_('policzek_p','widelki','-y'),sr('policzek_p'),m_('os_poch','korpus','+y'))
krok('Złóż szczęki na stole','Nośnik na szczękę dolną: 2 × M3×10 z góry i 2 × M3×10 stożkowe od spodu.\nPopychacz pod nośnik: 2 × M4×12 stożkowe, kowadełko M4×10 w czoło.\nGuma 19×24×2 na obu parach stóp, powierzchnie odtłuszczone.\nSzczęka górna z oprawkami na osi Ø5, sprężyny na łbach M3.\nSerwo na zawiasie: 0° = szczęki zamknięte, 15° = otwarte.',m_('szczeka_d','nosnik','+z',wzgl='korpus'),sr('szczeka','szczeka_stopy'),m_('popychacz','nosnik','-z',wzgl='korpus'),sr('popychacz','kowadelko'),[m_(f'guma_d{i}','szczeka_d','+z') for i in(1,2)],[m_(f'guma_g{i}','szczeka_g','-z') for i in(1,2)],[m_(f'oprawka_{i}','szczeka_g','-z') for i in(1,2)],sr('oprawki','sprezyny'),[m_(f'sprezyna_{i}','szczeka_d','+z') for i in(1,2)],m_('szczeka_g','szczeka_d','+z'),m_('os_szczek','szczeka_d','+y'),m_('serwo','szczeka_d','-y'),sr('serwo_l','serwo_p'),m_('ciegno','szczeka_g','-z'),m_('pinda','szczeka_d','+z'))
krok('Załóż szczęki na wózek posuwu','4 × M3×14 w wózek MGN12.\nPas GT2-9 zaciśnij w szczęce dolnej, naciąg rolką w napinaczu.\nPrzesuń szczęki do końca: popychacz ma oprzeć się o śrubę prostowania i podnieść tacę w ostatnich 16 mm.',m('nosnik','wozek_u','+y'),sr('wozek_u'),m_('pas_u','szczeka_d','-z',wzgl='korpus'))
krok('Załóż krańcówki','Uchwyty na M4×10, przełączniki na M2×14.\nJ1 na korpusie J1, J2 i J3 na końcówkach ramion, 0° i 15° na widłach.\nZa pierwszym razem ustaw je w środku fasolek.',m_('uchwyt_s1','korpus_j1','-x'),m_('uchwyt_s2','koncowka_1l','+x',wzgl='nasada_1'),m_('uchwyt_s3','koncowka_2l','+x',wzgl='nasada_2'),m('uchwyt_t0','widelki','-y'),m_('uchwyt_t15','widelki','-x'),m('kranc_j1','uchwyt_s1','-x'),[m('kranc_'+a,'uchwyt_'+b,'+z') for a,b in(('j2','s2'),('j3','s3'))],m('kranc_t0','uchwyt_t0','-y'),m('kranc_t15','uchwyt_t15','-x'),sr('krancowka',tylko=['uchwyt_s1','uchwyt_s2','uchwyt_s3','uchwyt_t15']),sr('krancowka_t0','mikro_s1','mikro_s2','mikro_s3','mikro_t0','mikro_t15'))
krok('Powieś szafkę i krańcówki osi Z','Szafka: 4 × M5×14 przez tylną blachę do rowków kolumny.\nKrańcówki Z w tylnym rowku kolumny: górna i dolna, uderza w nie ramię prowadnika.',m('szafka','blacha_kt','+x'),sr('szafka'),[m(f'uchwyt_z{a}','profil_kt','-y') for a in'gd'],[m_(f'kranc_z{a}',f'uchwyt_z{a}','+z') for a in'gd'],sr('krancowka',tylko=['uchwyt_zg','uchwyt_zd']),sr('mikro_zg','mikro_zd'))
krok('Załóż prowadniki kablowe','Prowadnik X w korycie, ruchomy koniec do uchwytu na płycie X.\nProwadnik Z: stały koniec na kolumnie, ruchomy na ramieniu oprawy nakrętki.\nProwadnik posuwu: stały koniec na belce, ruchomy na szczęce.\nPINDA pozycji X w obejmie tego samego uchwytu.',m('uchwyt_x','plyta_g2','+x'),sr('uchwyt_x'),m('pinda_x','uchwyt_x','-z'),sr('pinda_x'),m('prow_x','koryto_p','+x'),m('uchwyt_pz','profil_kt','-y'),sr('uchwyt_pz'),m('ramie_pz','oprawa_nakretki','-y'),sr('ramie_pz'),m('prow_z','ramie_pz','-y'),m_('uchwyt_us','belka','-y',wzgl='korpus'),sr('uchwyt_us'),m_('uchwyt_ur','szczeka_d','-y'),m_('prow_u','uchwyt_us','-y',wzgl='korpus'))
krok('Ułóż przewody','Wiązka ramienia: szafka, prowadnik Z, od dołu przez wał J1, wzdłuż L1, przez wał J2, wzdłuż L2, przez wał J3.\nPrzy każdej osi zostaw pętlę na pełny obrót, przy osi chwytaka na 15°.\nOpaska co 80 mm, przy pasach co 40 mm.\nKażdy przewód opisz na obu końcach.',kab(*[k[0] for k in kable.K]))
krok('Ustaw drukarki, regały i półki','Przód każdej drukarki 80 mm od krawędzi blatu.\n'+POZ+'Regały i półki skręć przed ustawieniem, przykręć w fasolkach, wypoziomuj śrubami M6×12.\nUcho na drzwi: wolna krawędź szyby, 230 mm nad blatem, taśma VHB, 24 h bez obciążenia.',
 [m(x,'szyna_g1','+z') for x in('mk4_1','mk4_2','x1','h2d')],[m(f'drzwi_{x}',x,'+z') for x in('x1','h2d')],[m(f'ucho_{x}',f'drzwi_{x}','+z') for x in('x1','h2d')],
 [y for r in('regal','regal_h') for y in(m(f'{r}_d',f'{r}_l','+x'),m(f'{r}_g',f'{r}_l','+x'),m(f'{r}_p',f'{r}_l','+x'),*sr(r))],m('regal_l','szyna_g1','+z'),m('regal_h_l','szyna_g1','+z'),sr('regal_stopa','regal_poziom'),
 [m(f'polka_{i}p',f'polka_{i}l','+x') for i in range(1,5)],sr('polka_skret','polka_h_skret'),[m(f'ogranicznik_{i}',f'polka_{i}l','+z') for i in range(1,5)],sr('ogranicznik'),[m(f'polka_{i}l','szyna_g1','+z') for i in range(1,5)],sr('polka_wkret','polka_h_wkret'))
krok('Przykręć flagi pozycji X','Pod blatem przy każdej stacji i jedna bazowa przy końcu stołu.\nŚruba M6 we fladze jest celem czujnika: odległość od PINDY 1,5 mm.\nPołożenie wzdłuż stołu ustawiasz fasolką, dokładnie dostroisz w programie.',[m(n,'szyna_d2','-z') for n in zlaczne.flagi()],sr('flaga','flaga_cel'))
P={'m1':'mk4_1','x1':'x1','h2d':'h2d','p4':'polka_4l','r':'szczeka_d'}; RG=[0,-.9659,.2588]; A=[]
for t in ('m1','x1','h2d','r1','r2','r3','r4','r5','r6','h1','h2','h3','p4'):
    rg=t[0] in'rh' and t[1:].isdigit(); d=RG if rg else '-y' if t in('x1','h2d') else '+z'
    A+=[m(f'zaczep_{t}',f'arkusz_{t}',d if rg else '-y'),m(f'arkusz_{t}',P.get(t,'regal_l' if t[0]=='r' else 'regal_h_l'),d)]
krok('Sklej płyty z zaczepami','Zaczep leży na płycie na szerokości 11 mm i wystaje 22 mm przed jej przód.\nZmatuj i odtłuść pas 11 mm.\nKlej epoksydowy 120 °C, 24 h pod dociskiem. Pod płytą nic nie może wystawać.\nLinię czyszczenia dyszy w G-code X1 i H2D przesuń poza zaczep, na Y ≥ 14 mm.',*A,m('wydruk_p4','arkusz_p4','+z'),m('zaczep_r','arkusz_r','-y'),m('arkusz_r','taca_l','+y'),m_('wydruk_r','arkusz_r','+z'))
krok('Ustaw śruby prostowania i 15°','Połóż poziomicę na zębach tacy, szczęki schowane.\nŚrubą prostowania M6×45 ustaw tacę poziomo: 1 obrót = 0,9°. Zakontruj obie nakrętki.\nWysuń szczęki i dwiema śrubami na widłach ustaw 15°: 1 obrót = 1,1°.\nPowtórz po pierwszym tygodniu pracy, wydruki osiadają.',show=['klocek','widelki'])
krok('Sprawdź mechanikę bez prądu','Przesuń ręką X na całej długości: brak zacięć na złączach szyn.\nPodnieś i opuść Z śrubą na pełny skok.\nObróć J1, J2, J3 w całym zakresie i sprawdź luz przewodów.\nKażda krańcówka ma kliknąć, zanim coś się zetknie.\nDopiero potem dokręć dolne siodło. Stęp krawędzie blach i profili.')
krok('Pierwsze uruchomienie z napędami','Obudowa zasilacza zamknięta, oba przyciski bezpieczeństwa sprawdzone.\nOznacz strefę ruchu: cała długość stołu i 0,8 m przed krawędzią.\nPrąd silnika posuwu ogranicz do 60 %, żeby nie wyginał popychacza.\nZacznij od 100 mm/s i małych prądów, bez płyty i bez ludzi w strefie.\nOdłącz zasilanie przy załadowanym ramieniu: oś Z ma stać. Jeśli opada, potrzebny jest hamulec albo druga nakrętka.')
i=next(i for i,k in enumerate(K) if 'flagi' in k['title']); K.insert(next(i for i,k in enumerate(K) if k['title'].startswith('Powieś koryto')),K.pop(i))      # flagi przed korytem, potem nie ma do nich dojścia
def main():
    brak=[n for n in R.body if n not in UZYTE]; assert not brak,('części bez kroku montażu',brak)
    import glob,re
    made=lambda *w:sorted(f.split('/')[-1][:-4] for f in glob.glob(KAT+'/*.part.txt') if any(re.search(r'^\s*made by '+x,open(f).read(),re.M) for x in w))
    UZ={b.split('(')[0].strip() for b in ()}; pl={d['file'].replace('.txt','') for d in json.load(open(BUILT))['bodies']}
    bl=[f for f in made('laser') if f in pl and f!='zaczep.part']; dr=[f for f in made('print') if f in pl and f!='wydruk.part']
    buy=[{'name':n,'count':s,**({'note':g[0].upper()+g[1:]} if g else {})} for p,n,s,g in LACZ if not any(n.startswith(('Śruba','Wkręt do drewna 4')) for _ in(0,))]+[{'name':n,'count':s,**({'note':g[0].upper()+g[1:]} if g else {})} for p,n,s,g,z in ELEK]
    dod={}
    for o,n,gd,d in zlaczne.spis():
        for x in filter(None,(y.strip() for y in d.split(','))):
            k=re.match(r'(\d+) (.*)',x); q=int(k[1]) if k and not x.startswith('2 podkładki DIN') else 1; naz=(k[2] if k else x)+' do '+o.split(' ISO')[0].split('×')[0]; dod[naz]=dod.get(naz,0)+n*q
    buy=[{'name':'Filament {material}','parts':dr,'note':'Około {parts.mass as mass}, części: {parts}','inputs':['material = PETG or ASA']},
      {'name':'Blacha {material}, 5 mm','parts':bl,'note':'Jedna grubość na wszystkie części. Cięcie laserem z plików DXF, potem gwinty i pogłębienia'},
      {'name':'Blacha {material}, 1 mm','parts':['zaczep.part'],'note':'Tylko zaczepy płyt, 15 sztuk'},
      {'name':'Profil {material} 20×40 rowek 6','parts':['profil.part','profil_ramienia.part'],'note':'Jedyny przekrój, razem 4,05 m: 2 × 1060, 4 × 394 i 1 × 352 mm. Zamówić 4,2 m'},
      {'name':'Rura {material} na wały i dystanse','parts':['piasta.part','dystans.part'],'note':'Ø32 lub Ø35/20, 0,4 m i Ø22 lub Ø25/14, 0,2 m, do toczenia'}]+buy+[{'name':n[0].upper()+n[1:],'count':c} for n,c in sorted(dod.items())]
    gw=[f for f in bl if re.search(r'made by laser.*then thread',open(f'{KAT}/{f}.txt').read())]
    mk=[{'parts':['profil_ramienia.part'],'steps':[{'title':'Wywierć 12 otworów Ø6 na wylot','note':'Naklej wzornik A4 na oba końce, zakładka CZOŁO do uciętego końca.\nWiertarka stołowa, rowek prowadzi wiertło.\nCztery takie same profile.','do':[{'tool':'drill','on':'dol'},{'tool':'drill','on':'gora'}]}]}]
    t={'title':'Build it','about':'Zakupy, wykonanie i montaż','show':'build','format':'4.158','buy':buy,
     'tools':['Klucze imbusowe 1,5–6 mm, 2,5 mm długi 60 mm','Klucze płaskie 5,5–10 mm','Klucz dynamometryczny 2–20 Nm','Wiertarka i wiertła 2,5 / 3,3 / 4,2 / 5 / 6 / 9 mm, pogłębiacz 90°','Gwintowniki M3, M4, M5, M6','Przymiar i struna 6 m','Suwmiarka','Poziomica','Lutownica do wkładek'],
     'inputs':['main.l1 = 320 mm','main.l2 = 320 mm','main.h_blatu = 890 mm'],'flexible':['pas_x','pas_j1','pas_j2','pas_j3','pas_u','prow_x','prow_z','prow_u','ciegno','sprezyna_1','sprezyna_2']+[n for n in R.body if n.startswith(('arkusz_','k_'))],
     'steps':K,'making':mk}
    json.dump(t,open(KAT+'/build_it.tab.txt','w'),ensure_ascii=False,indent=1); print(len(K),'kroków,',sum(len(k.get('moves',[])) for k in K),'ruchów')
main()
