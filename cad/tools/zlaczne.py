"""Elementy złączne: jedna tabela dla modelu i dla BOM. zloz.py woła dodaj(), bom.py czyta spis().
Każdy wiersz to grupa takich samych śrub w układzie części, w której siedzą. Trzpień jest rysowany średnicą rdzenia, gwintu nie widać."""
import math
RDZEN={2:1.5,2.5:1.9,3:2.4,4:3.2,5:4.1,6:4.9,8:6.6,4.5:3.4}
GLOWA={'imb':(1.5,1.0),'socz':(1.75,.55),'szesc':(1.7,.68),'wkret':(1.9,.45),'stoz':(1.4,.35),'brak':(0,0)}   # średnica i wysokość jako krotność d
def siatka(cx,cy,sx,sy): return [(cx+i*sx/2,cy+j*sy/2) for i in(-1,1) for j in(-1,1)]
def kolo(d,n=4,st=45): return [(d/2*math.cos(math.radians(st+360*i/n)),d/2*math.sin(math.radians(st+360*i/n))) for i in range(n)]
def oz(p,h): return [(x,y,h) for x,y in p]           # (x, y) i wysokość łba
def oy(p,h): return [(x,h,z) for x,z in p]
def ox(p,h): return [(h,y,z) for y,z in p]
T=[]
def g(klucz,opis,d,L,pts,kier,gdzie,na,leb='imb',nakr=None,dod='',rys=None):
    """opis: oznaczenie do BOM, pts: spód łba, kier: od łba do końca, nakr: odległość nakrętki od łba, dod: co jeszcze do tej śruby, rys: długość rysowana"""
    T.append(dict(k='zl_'+klucz,opis=opis,d=d,L=L,pts=pts,kier=kier,gdzie=gdzie,na=na if isinstance(na,(list,tuple)) else [na],leb=leb,nakr=nakr,dod=dod,rys=rys or L))
I='ISO 4762'
# ===== SZYNY, KOTWY, KORYTO =====
def szyna(n): return oz([(30+60*i,0) for i in range(n)],9.7)
g('szyna_3000','M4×20 '+I,4,20,szyna(50),'-z','szyny X do blatu',['szyna_g1','szyna_d2'],dod='wkładka do drewna M4×10')
g('szyna_2000','M4×20 '+I,4,20,szyna(33),'-z','szyny X do blatu',['szyna_g2','szyna_d1'],dod='wkładka do drewna M4×10')
g('kotwa_m8','M8×90 '+I,8,90,oz([(36,27)],46),'-z','kotwy pasa, na wylot przez blat',['kotwa_l','kotwa_p'],nakr=78,dod='nakrętka, 2 podkładki Ø24')
g('kotwa_m5','M5×20 '+I,5,20,oz([(51,84),(9,84)],10),'-z','stopy kotew',['kotwa_l','kotwa_p'],dod='wkładka do drewna M5×12, podkładka')
g('kotwa_docisk','M5×20 '+I,5,20,oy([(14,12),(30,12),(46,12)],-16),'+y','docisk pasa X',['kotwa_l','kotwa_p'],dod='wkładka mosiężna M5×8')
g('wieszak','Wkręt do drewna 4×25',4,25,oz([(0,149),(0,159)],-7),'+z','wieszaki koryta do blatu',[f'wieszak_{i}' for i in range(1,11)],'wkret')
g('flaga','Wkręt do drewna 4×20',4,20,oz([(26,0),(38,0)],-4),'+z','flagi pozycji do blatu',['@flagi'],'wkret')
g('flaga_cel','M6×8 ISO 4017',6,8,oz([(0,0)],-68.5+60),'+z','cel czujnika pozycji X, regulacja odległości',['@flagi'],'szesc',dod='wkładka mosiężna M6×6',rys=7.2)
# ===== BAZA =====
WX4=[(22,17),(48,17),(22,43),(48,43),(222,17),(248,17),(222,43),(248,43)]
g('wozki_x','M4×14 '+I,4,14,oz(WX4,5),'-z','płyty X (2 × 5 mm) do wózków, otwory Ø5 pozwalają ustawić prostopadłość',['plyta_g2'],dod='podkładka')
g('wozki_xd','M4×14 '+I,4,14,oz(WX4,0),'+z','płyty X (2 × 5 mm) do wózków, otwory Ø5 pozwalają ustawić prostopadłość',['plyta_d2'],dod='podkładka')
g('siodlo_g','M6×110 '+I,6,110,oz([(185,-12),(166,-12),(92,-8)],90),'-z','górne siodło do płyt X',['siodlo_g'],nakr=101,dod='nakrętka samohamowna, 2 podkładki')
g('siodlo_gt','M6×55 '+I,6,55,oz([(185,48),(166,48),(92,48)],34),'-z','górne siodło do płyt X, obniżony tył',['siodlo_g'],nakr=45.5,dod='nakrętka samohamowna, 2 podkładki')
g('siodlo_d','M6×120 '+I,6,120,oz([(185,-12),(166,-12),(92,-8),(185,48),(166,48),(92,48)],0),'+z','dolne siodło i płyta silnika X do płyt X',['siodlo_d'],nakr=106,dod='nakrętka samohamowna, 2 podkładki')
g('kolumna_bok','M5×50 '+I,5,50,ox([(-155,18),(-155,72),(-95,18),(-95,72)],194),'-x','siodła do boku kolumny, fasolki w blasze ±2,5',['siodlo_g','siodlo_d'],dod='podkładka, nakrętka rowkowa M5')
g('kolumna_tyl','M5×25 '+I,5,24,oy([(120,18),(120,72),(140,18),(140,72)],-67),'-y','siodła do tyłu kolumny',['siodlo_g','siodlo_d'],dod='podkładka, nakrętka rowkowa M5')
g('silnik_x','M5×20 ISO 10642',5,20,oz(siatka(238,-25,47.14,47.14),3.2),'-z','silnik X, łby wpuszczone, bo nad nimi biegnie pas',['plyta_mx'],'stoz',dod='nakrętka samohamowna')
g('rolki_x','M5×25 '+I,5,25,oz([(266,-6.9),(210,-6.9)],25.2),'-z','osie rolek X, gwint w płycie',['plyta_mx'],dod='podkładka, tulejka dystansowa 5/8×4')
ZB=[-505,-415,-335,-255,-170,10,190,270,350,430,505]
g('blacha_p','M5×10 ISO 7380',5,10,ox([(y,z) for y in(-30,30) for z in ZB],0),'+x','przednia blacha kolumny',['blacha_kp'],'socz',dod='nakrętka rowkowa M5')
g('blacha_t','M5×10 ISO 7380',5,10,ox([(y,z) for y in(-30,30) for z in ZB if z not in(-255,-170)],5),'-x','tylna blacha kolumny',['blacha_kt'],'socz',dod='nakrętka rowkowa M5')
g('szafka','M5×14 '+I,5,14,ox([(-30,71),(30,71),(-30,156),(30,156)],4),'-x','szafka do kolumny, przez tylną blachę',['szafka'],dod='podkładka, nakrętka rowkowa M5')
g('szyna_z','M4×14 '+I,4,14,ox([(0,-450+60*i) for i in range(16)],9.7),'-x','szyna Z do gwintów przedniej blachy',['szyna_z'])
G4=[(15,-30),(-5,-30),(15,30),(-5,30)]
g('glowica_g','M6×35 '+I,6,35,oz(G4,20),'-z','głowica górna do czół profili',['glowica_zg'],dod='podkładka')
g('glowica_d','M6×35 '+I,6,35,oz(G4,-20),'+z','głowica dolna do czół profili',['glowica_zd'],dod='podkładka')
g('silnik_z','M3×14 '+I,3,14,oz(siatka(-40,-71,31,31),40),'+z','silnik Z, od dołu głowicy',['glowica_zg'])
g('uchwyt_x','M4×16 '+I,4,16,oz([(56,52),(74,52)],6),'-z','uchwyt prowadnika X i czujnika, gwint w płycie',['uchwyt_x'],dod='podkładka')
g('pinda_x','M3×16 '+I,3,16,oy([(28,-4)],82.5),'-y','obejma czujnika pozycji X',['uchwyt_x'],dod='wkręca się w wydruk')
# ===== OŚ Z i J1 =====
g('wozki_z','M4×14 '+I,4,14,ox([(y,z) for y in(12,38) for z in(-73,-47,27,53)],72),'+x','płyty Z (2 × 5 mm) do wózków',['plyta_z2'],dod='podkładka')
g('korpus_j1','M6×120 '+I,6,120,ox([(y,z) for y in(31,-31) for z in(14,-40,-82)],-46.6),'+x','obie połówki korpusu J1 do gwintów w płytach Z',['korpus_j1'],dod='podkładka Ø18 DIN 9021')
g('oprawa','M5×25 '+I,5,25,ox([(-2,-32),(-2,2),(-26,-15)],94),'-x','oprawa nakrętki do płyt Z',['oprawa_nakretki'],dod='podkładka')
g('nakretka','M4×20 '+I,4,20,oz([(0,15.5),(0,-15.5)],8),'-z','kołnierz nakrętki Tr12',['nakretka'],dod='wkładka mosiężna M4×8, wiercić kołnierz')
g('ramie_pz','M4×40 '+I,4,40,oy([(78,5),(106,5),(78,-35),(106,-35)],-97),'+y','ramię prowadnika Z',['ramie_pz'],dod='wkładka mosiężna M4×8')
g('uchwyt_pz','M5×12 '+I,5,12,oy([(10,-12),(10,12)],-6),'+y','uchwyt stały prowadnika Z',['uchwyt_pz'],dod='nakrętka rowkowa M5')
g('plyta_m1','M5×25 '+I,5,25,oz([(34,-70),(34,-47),(57,-70),(57,-47)],5),'-z','płyta silnika J1, fasolki ±4 do naciągu pasa',['plyta_m1'],nakr=19.2,dod='nakrętka samohamowna, 2 podkładki')
g('przekl_j1','M3×10 '+I,3,10,oz(siatka(0,-80,31,31),5),'-z','przekładnia J1',['plyta_m1'])
# ===== RAMIĘ =====
def ram(xs,h,s): return oy([(x,z) for x in xs for z in(10,30)],h)
g('nasada','M5×100 '+I,5,100,ram((-29,29,54),-46,1),'+y','nasady ramion, przez oba profile; zaciskają wał',['nasada_1','nasada_2'],nakr=92.2,dod='nakrętka samohamowna, 2 podkładki Ø15')
g('koncowka','M5×100 '+I,5,100,ram((-54,-29,29),-46,1),'+y','końcówki ramion, przez oba profile; ściskają połówki na łożyskach',['koncowka_1l','koncowka_2l'],nakr=92.2,dod='nakrętka samohamowna, 2 podkładki Ø15')
g('kolo_duze','M4×25 '+I,4,25,oz(kolo(56),5),'+z','koła J1 i J2 do nasad, od spodu',['kolo_j1','kolo_j2'],dod='wkładka mosiężna M4×8')
g('kolo_j3','M4×20 '+I,4,20,oz(kolo(35),5),'+z','koło J3 do piasty, od spodu',['kolo_j3'],dod='wkładka mosiężna M4×8')
g('piasta_j3','M4×35 '+I,4,35,oy([(31,8)],-13),'+y','zacisk piasty J3',['piasta_j3'],nakr=26.2,dod='nakrętka samohamowna')
g('kolnierz','M4×30 '+I,4,30,oy([(-24,26)],-12),'+y','zacisk kołnierza J3',['kolnierz'],nakr=24.2,dod='nakrętka samohamowna')
g('plyta_m','M4×10 '+I,4,10,oz(siatka(0,0,54,72),5),'-z','płyty silników J2 i J3 w rowkach profili, przesuw napina pas',['plyta_m2','plyta_m3'],dod='podkładka, nakrętka rowkowa M4')
g('silnik_m','M3×8 ISO 7380',3,8,oz(siatka(0,0,31,31),5),'-z','przekładnia J2 i silnik J3, niski łeb pod pasem',['plyta_m2','plyta_m3'],'socz')
# ===== KRAŃCÓWKI =====
UCH=['uchwyt_s1','uchwyt_s2','uchwyt_s3','uchwyt_t15','uchwyt_zg','uchwyt_zd']
g('krancowka','M4×10 '+I,4,10,ox([(0,-20),(0,-40)],4),'-x','uchwyty krańcówek, fasolki ±4',UCH,dod='podkładka, wkładka M4×8 (osie Z: nakrętka rowkowa M4)')
g('krancowka_t0','M4×10 '+I,4,10,ox([(0,-14),(0,-28)],4),'-x','uchwyty krańcówek, fasolki ±4',['uchwyt_t0'],dod='podkładka, wkładka M4×8 (osie Z: nakrętka rowkowa M4)')
for n,xs,pod in (('s1',17.25,0),('s2',24.87,0),('s3',24.87,0),('t0',14.,1),('t15',9.8,1),('zg',14.2,0),('zd',14.2,0)):
    g('mikro_'+n,'M2×14 '+I,2,14,oz([(xs,-4.75),(xs,4.75)],-10.4 if pod else 6.4),'+z' if pod else '-z','mikroprzełączniki, fasolki ±8',['uchwyt_'+n],dod='nakrętka, podkładka')
# ===== CHWYTAK =====
g('widelki','M6×25 '+I,6,25,oz(kolo(50),16),'-z','widły do kołnierza J3',['kolnierz'],dod='wkładka mosiężna M6×10')
POL=[(-60,39),(-15,39),(26,39)]
g('policzek_l','M5×16 '+I,5,16,oy(POL,0),'-y','policzki do wideł',['policzek_l'],dod='wkładka mosiężna M5×8')
g('policzek_p','M5×16 '+I,5,16,oy(POL,-5),'+y','policzki do wideł',['policzek_p'],dod='wkładka mosiężna M5×8')
g('klocek','M5×12 '+I,5,12,oy([(-35,-38),(-35,-58)],0),'-y','klocek zderzaka do policzka',['policzek_l'],dod='wkładka mosiężna M5×8')
g('zderzak','M6×45 ISO 4017',6,45,ox([(44.5,-48)],-50),'+x','śruba prostowania, ustawia poziom tacy (1 obrót = 0,9°)',['klocek'],'szesc',nakr=29.2,dod='2 nakrętki')
g('opor15','M6×45 ISO 4017',6,45,oz([(-86.4,-30),(-86.4,30)],53.7),'-z','śruby kąta chwytania 15° (1 obrót = 1,1°)',['widelki'],'szesc',nakr=3.4,dod='nakrętka, wkładka mosiężna M6×10')
g('belka','M4×14 '+I,4,14,oz([(-28,-10),(2,-10),(-28,10),(2,10)],-61.9),'+z','belka w korpusie, od spodu',['korpus'],dod='podkładka, nakrętka rowkowa M4')
g('taca_l','M4×14 '+I,4,14,oy([(-9,-10),(5,-10)],102),'-y','zęby tacy, otwory 4,8 na ustawienie wysokości',['korpus'],dod='podkładka')
g('taca_p','M4×14 '+I,4,14,oy([(-9,-10),(5,-10)],-102),'+y','zęby tacy, otwory 4,8 na ustawienie wysokości',['korpus'],dod='podkładka')
g('przekl_u','M3×10 '+I,3,10,oy([(-62+x,-41.3+z) for x,z in siatka(0,0,31,31)],26),'-y','przekładnia posuwu, fasolki ±3 do naciągu pasa',['korpus'],dod='podkładka')
g('napinacz','M6×20 '+I,6,20,ox([(-10,0),(10,0)],5),'-x','napinacz do czoła belki',['napinacz'])
g('rolka_u','M5×20 '+I,5,20,oy([(-8.5,2.7)],43.5),'-y','oś rolki posuwu w fasolce ±3',['napinacz'],dod='nakrętka')
g('szyna_u','M3×10 '+I,3,10,oz([(12.5+25*i,0) for i in range(12)],3.5),'-z','szyna MGN12 do rowka belki',['szyna_u'],dod='nakrętka rowkowa M3',rys=9.5)
g('wozek_u','M3×14 '+I,3,14,oz(siatka(0,10,20,20),-10.5),'-z','szczęka dolna i nośnik do wózka MGN12',['szczeka_d'],dod='podkładka')
g('szczeka','M3×10 '+I,3,10,oz([(-4,-57),(-4,57)],-10.5),'-z','szczęka dolna do nośnika, gwint w blasze',['szczeka_d'])
g('szczeka_stopy','M3×10 ISO 10642',3,10,oz([(29,-57),(29,57)],-20),'+z','szczęka dolna do nośnika, od spodu',['nosnik'],'stoz',dod='wkładka mosiężna M3×5',rys=8)
g('popychacz','M4×12 ISO 10642',4,12,oz([(4,54.6),(19,54.6)],-17.5),'-z','popychacz do nośnika, łeb stożkowy',['nosnik'],'stoz',dod='wkładka mosiężna M4×8')
g('kowadelko','M4×10 ISO 7380',4,10,ox([(44.5,-48)],-42.8),'+x','kowadełko popychacza, styk ze śrubą prostowania',['popychacz'],'socz',dod='wkładka mosiężna M4×8')
g('oprawki','M3×16 '+I,3,16,oz([(1.2,-48),(14.8,-48),(1.2,48),(14.8,48)],8.5),'-z','oprawki osi do szczęki górnej',['szczeka_g'],dod='nakrętka')
g('sprezyny','M3×10 '+I,3,10,oz([(-5,-30),(-5,30)],3.5),'+z','gniazda sprężyn na szczęce górnej, łeb w środku sprężyny',['szczeka_g'],nakr=5.2,dod='nakrętka')
g('serwo_l','M3×12 '+I,3,12,oy([(-12.5,-27),(-12.5,-37)],-53.5),'+y','serwo do szczęki dolnej',['szczeka_d'],dod='wkręca się w wydruk')
g('serwo_p','M3×16 '+I,3,16,oy([(36.5,-27),(36.5,-37)],-57.5),'+y','serwo i uchwyt prowadnika posuwu',['szczeka_d'],dod='wkręca się w wydruk')
g('uchwyt_us','M4×8 ISO 10642',4,8,oy([(0,0)],-2.6),'+y','uchwyt stały prowadnika posuwu',['uchwyt_us'],'stoz',dod='nakrętka rowkowa M4')
# ===== REGAŁY I PÓŁKI =====
def regal(k,poz,gl,p0,na):
    dl=gl*math.cos(math.radians(15)); h=p0+poz*26+12
    g(k,'M5×25 '+I,5,25,oy([(dl+8,z) for z in(15,45,h-55,h-25)],0),'-y','boki regałów do łączników',na,dod='podkładka, wkładka mosiężna M5×8')
regal('regal',7,257,75,['regal_l','regal_p']); regal('regal_h',4,320,95,['regal_h_l','regal_h_p'])
RG=['regal_l','regal_p','regal_h_l','regal_h_p']
g('regal_stopa','Wkręt do drewna 4×25',4,25,oz([(45,-30),(155,-30)],8),'-z','regały do blatu, fasolki ±5',RG,'wkret')
g('regal_poziom','M6×12 ISO 4026',6,12,oz([(70,-30),(130,-30)],8),'-z','poziomowanie regałów',RG,'brak',dod='wkładka mosiężna M6×6',rys=8)
for k,b,gl,na in (('polka',262,257,[f'polka_{i}{s}' for i in(1,2,3) for s in'lp']),('polka_h',362,320,['polka_4l','polka_4p'])):
    w=b/2
    g(k+'_wkret','Wkręt do drewna 4×25',4,25,oz([(45,w-20),(gl-60,w-20)],5),'-z','półki do blatu, fasolki ±4',na,'wkret')
    g(k+'_skret','M5×16 '+I,5,16,oy([(40,45),(90,45),(gl-50,45)],5.1),'-y','połówki półki',[x for x in na if x[-1]=='l'],nakr=10.4,dod='nakrętka, 2 podkładki')
g('ogranicznik','M4×12 '+I,4,12,ox([(-20,-24),(20,-24)],6),'-x','ograniczniki półek, fasolki ±4',[f'ogranicznik_{i}' for i in range(1,5)],dod='podkładka, wkładka mosiężna M4×8')
def czesc(t):
    """Plik części: wszystkie śruby grupy jako jedna bryła wieloczęściowa"""
    d,L,s=t['d'],t['rys'],1 if t['kier'][0]=='+' else -1; ax='xyz'.index(t['kier'][1]); D,H=(v*d for v in GLOWA[t['leb']]); r=RDZEN[d]
    pl=('yz','xz','xy')[ax]; grupy={}
    for p in t['pts']: grupy.setdefault(round(p[ax],3),[]).append(tuple(round(v,3) for i,v in enumerate(p) if i!=ax))
    o=[f'part "Śruby: {t["gdzie"]}" {{','  material "Steel 8.8" (density: 7850 kg/m3, modulus: 205000 MPa, yield: 640 MPa)','  color "#8b9299"','  bought',f'  designation "{t["opis"]}"',f'  // {len(t["pts"])} szt., {t["gdzie"]}'+(f'; do każdej: {t["dod"]}' if t['dod'] else '')]
    def wal(n,a,b,fig,pts):
        lo,hi=min(a,b),max(a,b); off=-hi if ax==1 else lo
        o.append(f'  sketch {n}_o on {pl}({off:g}) {{ o = repeat({fig}, at: [{", ".join(f"[{u:g}, {v:g}]" for u,v in pts)}]) }}' if len(pts)>1 else f'  sketch {n}_o on {pl}({off:g}) {{ o = repeat({fig}, at: [[{pts[0][0]:g}, {pts[0][1]:g}]]) }}')
        o.append(f'  {n} = extrude({n}_o, {hi-lo:g})')
    hexa=lambda w:'polygon(['+', '.join(f'[{w/math.sqrt(3)*math.cos(math.radians(30+60*i)):.3f}, {w/math.sqrt(3)*math.sin(math.radians(30+60*i)):.3f}]' for i in range(6))+'])'
    for i,(h,pts) in enumerate(sorted(grupy.items())):
        wal(f'trzpien_{i+1}',h-(0.2*s if D else 0),h+s*L,f'circle(d: {r:g})',pts)
        if D: wal(f'leb_{i+1}',h,h-s*H,hexa(D) if t['leb']=='szesc' else f'circle(d: {D:g})',pts)
        if t['nakr']: wal(f'nakretka_{i+1}',h+s*t['nakr'],h+s*(t['nakr']+.8*d),hexa({3:5.5,4:7,5:8,6:10,8:13}[d]),pts)
    return '\n'.join(['partdown 2']+o+['  frame o = place(origin: [0, 0, 0], z: [0, 0, 1])','}',''])
def flagi(): 
    from zloz import STACJE
    return [f'flaga_{n}' for n in STACJE]+['flaga_baza']
def cele(t): return [x for n in t['na'] for x in(flagi() if n=='@flagi' else [n])]
def dodaj(kat,wstaw):
    """Zapisuje pliki części i wstawia je do złożenia; wstaw(nazwa, plik, część nadrzędna)"""
    for t in T:
        open(f'{kat}/{t["k"]}.part.txt','w').write(czesc(t)); na=cele(t)
        for i,n in enumerate(na): wstaw(t['k'] if len(na)==1 else f'{t["k"]}_{i+1}',t['k'],n)
def spis():
    """Zestawienie do BOM: (oznaczenie, sztuk, gdzie, co jeszcze)"""
    w={}
    for t in T: n=len(t['pts'])*len(cele(t)); k=(t['opis'],t['dod']); a=w.setdefault(k,[0,[]]); a[0]+=n; t['gdzie'] in a[1] or a[1].append(t['gdzie'])
    return [(o,n,'; '.join(gd),dod) for (o,dod),(n,gd) in sorted(w.items(),key=lambda x:(x[0][0].split('×')[0],x[0][0]))]
if __name__=='__main__':
    for x in spis(): print(*x,sep=' | ')
