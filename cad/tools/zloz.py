#!/usr/bin/env python3
"""Składa main.asm.txt z tabeli części. Użycie: zloz.py KATALOG_PROJEKTU, potem cad KATALOG --migrate (dopisuje jednostki)"""
import math, sys, zlaczne, kable
from pochylenie import theta,baza
L=320.0; J1Y=-150.0
def ik(wx,wy,phi,elbow=-1):
    dx,dy=wx,wy-J1Y; r=math.hypot(dx,dy); c=(r*r-2*L*L)/(2*L*L)
    assert abs(c)<=1,(wx,wy)
    j2=elbow*math.acos(c); j1=math.atan2(dy,dx)-math.atan2(L*math.sin(j2),L+L*math.cos(j2))
    j1,j2=math.degrees(j1)%360,math.degrees(j2); return j1,j2,(phi-j1-j2+180)%360-180
ZR=874.0                  # środek grubości blatu
HB=890.0                  # wierzch blatu
KR=334.0                  # od osi J3 do przodu płyty przy wysuniętym posuwie (292 + 42)
WX=-540.0                 # przegub J3 względem bazy przy stacji: kolumna stoi z prawej, ramię pracuje po lewej
YD=80.0                   # przód obudów drukarek od krawędzi blatu
# Płyty: szerokość, głębokość, cofnięcie J3 w przejeździe z płytą (wx, wy)
PLYTY={'mk4':(254,241,WX,-288.),'x1':(257,257,WX,-305.),'h2d':(350,320,WX,-368.)}
# Stacje: x środka, y przodu płyty od krawędzi blatu, T wysokość spodu płyty od podłogi
STACJE={
 'mk4_1':dict(x=-2330,y=YD,T=HB+88,ark='mk4'),'mk4_2':dict(x=-1780,y=YD,T=HB+88,ark='mk4'),
 'x1':dict(x=-1230,y=YD+65,T=HB+128,ark='x1'),'h2d':dict(x=-680,y=YD+70,T=HB+142,ark='h2d'),
 'regal':dict(x=-200,y=YD,T=HB+75,ark='x1',poziomy=7),'regal_h':dict(x=180,y=YD,T=HB+95,ark='h2d',poziomy=4),
 'polka_1':dict(x=555,y=YD,T=HB+88,ark='x1'),'polka_2':dict(x=850,y=YD,T=HB+88,ark='x1'),'polka_3':dict(x=1145,y=YD,T=HB+88,ark='x1'),'polka_4':dict(x=1510,y=YD,T=HB+88,ark='h2d')}
PODZ=26                   # podziałka regałów w pionie, rowki mają spadek 15 stopni
# Drzwi: x zawiasu, y lica drukarki, promień, spód, wysokość, wysokość ucha (od podłogi)
DRZWI={'x1':dict(x=-1410,y=YD,R=360,z=HB+45,h=360,ucho=HB+230),'h2d':dict(x=-905,y=YD,R=420,z=HB+50,h=540,ucho=HB+230)}
J1Z=(75,285)               # zakres J1; 180 = ramię w lewo, wzdłuż stołu
OSX=(-2480,2150)          # zakres osi X
def wy(st): return st['y']-KR
def ze_stacji(st): return st['x']-WX
if __name__=='__main__':
    out=[]; W=out.append
    W('''partdown 2
// Robot SCARA na szynie dla czterech drukarek: 2 × MK4, X1, H2D
// Układ: x wzdłuż stołu (0 = środek), y w głąb od przedniej krawędzi, z od podłogi, wymiary w mm
// Płaszczyzna robocza T = spód płyty roboczej. Oś Z = 0, gdy T leży w połowie grubości blatu
// Stół istnieje i nie jest modelowany: blat 5200 x 900 x 32, wierzch na h_blatu, przednia krawędź na y = 0
assembly "Robot na szynie dla 4 drukarek" {
  param l1: length = 320 in 260..380 "Długość ramienia L1"
  param l2: length = 320 in 260..380 "Długość ramienia L2"
  // why: wysokość blatu 890 podana przez użytkownika
  param h_blatu: length = 890 in 700..1000 "Wysokość wierzchu blatu"
''')
    WST={}
    def fix(name,part,parent,at,z='0, 0, 1',x='1, 0, 0',args='',mirror=''):
        WST[name]=(parent,at,z,x,mirror)
        a=(', '+args if args else '')+(f', mirror: {mirror}' if mirror else '')
        W(f'  use {name} = part("{part}.part"{a})')
        orient='z: [0, 0, 1]' if (z,x)==('0, 0, 1','1, 0, 0') else f'z: [{z}], x: [{x}]'
        o='[%s]'%', '.join(f'{v:g}' if isinstance(v,float) else str(v) for v in at)
        if parent=='world':
            W(f'  frame m_{name} = place(origin: {o}, {orient})')
            W(f'  joint j_{name} = fixed(m_{name}, {name}.o, same_way: true)')
        elif all(v==0 for v in at) and orient=='z: [0, 0, 1]':
            W(f'  joint j_{name} = fixed({parent}.o, {name}.o, same_way: true)')
        else:
            W(f'  joint j_{name} = fixed({parent}.o, {name}.o, same_way: true, offset_a: place(origin: {o}, {orient}))')
    X='1, 0, 0'; Y='0, 1, 0'; Zd='0, 0, -1'; Xm='-1, 0, 0'; Ym='0, -1, 0'
    x0=ze_stacji(STACJE['mk4_2']); T0=HB+135      # położenie, w którym model się otwiera
    W('  // ===== SZYNY I NAPĘD X, przykręcane do istniejącego blatu =====')
    W('  // why: złącza odcinków szyn są przesunięte, żeby górne i dolne nie wypadły w jednym miejscu')
    fix('szyna_g1','szyna_x','world',[-2500,30,'h_blatu'],args='dlugosc: 3000')
    fix('szyna_g2','szyna_x','world',[500,30,'h_blatu'],args='dlugosc: 2000')
    fix('szyna_d1','szyna_x','world',[-500,30,'h_blatu - 32'],z=Zd,x=Xm,args='dlugosc: 2000')
    fix('szyna_d2','szyna_x','world',[2500,30,'h_blatu - 32'],z=Zd,x=Xm,args='dlugosc: 3000')
    W('  // why: pas pod blatem nie zbiera brudu i nie przeszkadza drzwiom; stoi na boku w ceowniku, więc nie zwisa')
    fix('pas_x','pas_x','world',[0,6,'h_blatu - 51.5'])
    for n,x in (('l',-1250),('p',1250)): fix(f'listwa_{n}','listwa_pasa','world',[x,4.7,'h_blatu - 33'])
    fix('kotwa_l','kotwa_pasa','world',[-2502,0,'h_blatu - 32'],z=Zd,x=Xm)
    fix('kotwa_p','kotwa_pasa','world',[2502,0,'h_blatu - 32'],z=Zd,mirror='xy')
    W('  // Koryto prowadnika X; lewa połowa wisi wyżej o grubość prowadnika')
    fix('koryto_l','koryto','world',[-1305,100,'h_blatu - 125'],args='dlugosc: 2390')
    fix('koryto_p','koryto','world',[1195,100,'h_blatu - 145'],args='dlugosc: 2610')
    for i in range(10):
        x=-2250+500*i; fix(f'wieszak_{i+1}','wieszak_koryta','world',[x,0,'h_blatu - 32'],args='opuszczenie: 93' if x<0 else '')
    W('\n  // ===== STACJE =====')
    for n in ('mk4_1','mk4_2'): fix(n,'drukarka','world',[STACJE[n]['x'],STACJE[n]['y']+225,'h_blatu'],args='glowica_z: 210')
    W('  // why: stół X1 i H2D zjeżdża do wymiany nisko, żeby pochylona płyta z wysokim wydrukiem minęła głowicę')
    fix('x1','bambu','world',[STACJE['x1']['x'],DRZWI['x1']['y'],'h_blatu'],args='stol_z: 128')
    fix('h2d','bambu','world',[STACJE['h2d']['x'],DRZWI['h2d']['y'],'h_blatu'],args='szerokosc: 492, glebokosc: 514, wysokosc: 626, otwor: 400, prog: 70, nadproze: 540, stol_z: 142, stol_y: 70, plyta_s: 350, plyta_g: 320, dysza_z: 460')
    W('  // why: drzwi otwiera ramię hakiem na zębie tacy; 0 = zamknięte. H2D: strona zawiasu przyjęta jak w X1, sprawdzić')
    for n,d in DRZWI.items():
        W(f"  frame zawias_{n} = place(origin: [{d['x']}, {d['y']:g}, h_blatu + {d['z']-HB:g}], z: [0, 0, -1], x: [1, 0, 0])")
        W(f"  use drzwi_{n} = part(\"drzwi.part\", szerokosc: {d['R']}, wysokosc: {d['h']})")
        W(f"  joint d_{n} = revolute(zawias_{n}, drzwi_{n}.os_, same_way: true, limit: 0..95 deg, at: 0 deg)")
        fix(f'ucho_{n}','ucho_drzwi',f'drzwi_{n}',[d['R'],-5,d['ucho']-d['z']],z=Zd)
    def ark(n,x,z,y=YD,t='mk4',kat=0):
        b,g=PLYTY[t][:2]; c,s=math.cos(math.radians(kat)),math.sin(math.radians(kat)); fix(f'arkusz_{n}','arkusz','world',[x,y,z],z=f'0, {s:.6f}, {c:.6f}' if kat else '0, 0, 1',x=f'0, {c:.6f}, {-s:.6f}' if kat else Y,args='' if t=='mk4' else f'szerokosc: {b}, glebokosc: {g}')
        fix(f'zaczep_{n}','zaczep',f'arkusz_{n}',[0,0,0])
    for i,n in enumerate(('mk4_1','x1','h2d')):
        t=STACJE[n]; ark(('m1','x1','h2d')[i],t['x'],f"h_blatu + {t['T']-HB:g}",t['y'],t['ark'])
    for r_,n in (('','regal'),('h_','regal_h')):
        t=STACJE[n]; b,g=PLYTY[t['ark']][:2]; w=b/2+6.5; p0=t['T']-HB; a=f"poziomy: {t['poziomy']}, glebokosc: {g}, pierwszy: {p0:g}"; hg=p0+t['poziomy']*PODZ+12-70; gl=g*math.cos(math.radians(15))
        fix(f'regal_{r_}l','regal_bok','world',[t['x']-w,YD,'h_blatu'],x=Y,mirror='none',args=a)
        fix(f'regal_{r_}p','regal_bok','world',[t['x']+w,YD,'h_blatu'],x=Y,mirror='xz',args=a)
        for k,z in (('d',0),('g',hg)): fix(f'regal_{r_}{k}','regal_lacznik','world',[t['x'],YD+gl+1,f'h_blatu + {z:g}'],x=Y,args=f'dlugosc: {2*w-30:g}')
    for k in range(1,7): ark(f'r{k}',STACJE['regal']['x'],f"h_blatu + {STACJE['regal']['T']-HB+PODZ*k:g}",t='mk4' if k%2 else 'x1',kat=15)
    for k in range(1,4): ark(f'h{k}',STACJE['regal_h']['x'],f"h_blatu + {STACJE['regal_h']['T']-HB+PODZ*k:g}",t='h2d',kat=15)
    for i in range(1,5):
        t=STACJE[f'polka_{i}']; b,g=PLYTY[t['ark']][:2]; a='' if i<4 else f'szerokosc: {b+12}, glebokosc: {g}'
        fix(f'polka_{i}l','polka','world',[t['x'],YD,'h_blatu'],x=Y,args=a,mirror='none'); fix(f'polka_{i}p','polka','world',[t['x'],YD,'h_blatu'],x=Y,args=a,mirror='xz')
        fix(f'ogranicznik_{i}','ogranicznik','world',[t['x'],YD+g+1,'h_blatu + 88'],x=Y)
    ark('p4',STACJE['polka_4']['x'],'h_blatu + 88',t='h2d'); fix('wydruk_p4','wydruk','arkusz_p4',[160,0,0.5])
    W('\n  // ===== BAZA: oś X =====')
    W('  frame tor_x = place(origin: [0, 0, h_blatu + 28], z: [1, 0, 0], x: [0, 1, 0])')
    W('  // Początek bazy leży pod osią J1; kolumna stoi 130 na prawo, dzięki temu ramię nie zawadza o drzwi drukarek')
    W('  use plyta_g = part("plyta_x.part")')
    W(f'  joint os_x = prismatic(tor_x, plyta_g.ox, same_way: true, limit: {OSX[0]}..{OSX[1]}, at: {x0:g})')
    B='plyta_g'
    for i,x in ((1,35),(2,235)): fix(f'wozek_g{i}','wozek_hgh15',B,[x,30,-28]); fix(f'wozek_d{i}','wozek_hgh15',B,[x,30,-60],z=Zd)
    fix('plyta_g2','plyta_x',B,[0,0,5]); fix('plyta_d','plyta_x',B,[0,0,-93]); fix('plyta_d2','plyta_x',B,[0,0,-98])
    fix('siodlo_g','siodlo',B,[0,0,10],args='wyciecie: 56'); fix('siodlo_d','siodlo',B,[0,0,-188])
    fix('plyta_mx','plyta_silnika_x',B,[0,0,-88]); fix('silnik_x','silnik_x',B,[238,-25,-88])
    fix('kolo_x','kolo',B,[238,-25,-81.5],args='dp: 31.83, b: 18, otwor: 8, pas: 16')
    for i,x in ((1,266),(2,210)): fix(f'rolka_x{i}','lozysko',B,[x,-6.9,-79],args='d: 5, dz: 22, b: 15')
    for k,y in (('p',-155),('t',-95)): fix(f'profil_k{k}','profil',B,[130,y,-54],args='dlugosc: 1060')
    fix('blacha_kp','blacha_kolumny',B,[105,-125,-54]); fix('blacha_kt','blacha_kolumny',B,[150,-125,-54])
    fix('szyna_z','szyna_z',B,[105,-125,-54],x=Xm)
    fix('glowica_zg','glowica_z_gora',B,[125,-125,476]); fix('glowica_zd','glowica_z_dol',B,[125,-125,-584])
    fix('sruba_z','sruba_tr12',B,[85,-196,-54])
    fix('loz_zg','lozysko',B,[85,-196,476],args='d: 12, dz: 28, b: 8'); fix('loz_zd','lozysko',B,[85,-196,-592.5],args='d: 12, dz: 28, b: 8')
    fix('sprzeglo','pierscien',B,[85,-196,488.5],args='d: 12.1, dz: 22, b: 25')
    fix('silnik_z','silnik_mk3',B,[85,-196,526],z=Zd)
    fix('szafka','szafka',B,[155,-125,-380])
    W('\n  // ===== OŚ Z: wartość to położenie płaszczyzny roboczej względem środka blatu =====')
    W('  use plyta_z = part("plyta_z.part")')
    W(f'  joint os_z = prismatic(plyta_g.o, plyta_z.o, same_way: true, limit: -400..412, at: {T0-ZR:g}, offset_a: place(origin: [0, -150, -44], z: [0, 0, 1]))')
    C='plyta_z'
    fix('plyta_z2','plyta_z',C,[-5,0,0])
    for k,z in (('zd',-60),('zg',40)): fix(f'wozek_{k}','wozek_hgh15',C,[105,25,z],z=Xm,x='0, 0, 1')
    fix('korpus_j1','korpus_j1',C,[0,0,0]); fix('pokrywa_j1','pokrywa_j1',C,[0,0,0])
    fix('oprawa_nakretki','oprawa_nakretki',C,[0,0,0]); fix('nakretka','nakretka_tr12',C,[85,-46,-54],z=Zd)
    fix('loz_j1g','lozysko',C,[0,0,13]); fix('loz_j1d','lozysko',C,[0,0,-77])
    fix('plyta_m1','plyta_silnika_j1',C,[0,0,15]); fix('przekl_j1','przekladnia',C,[0,-80,15]); fix('silnik_j1','silnik_mk3',C,[0,-80,-40])
    fix('kolo_j1m','kolo',C,[0,-80,28.15],args='b: 17, pas: 15.4')
    fix('pas_j1','pas',C,[0,0,29],x='0, -1, 0',args='rozstaw: 80')
    W('\n  // ===== RAMIĘ L1 =====')
    j1,j2,j3=ik(WX,PLYTY['mk4'][3],90)
    W('  use nasada_1 = part("nasada.part")')
    W(f'  joint j1 = revolute(plyta_z.o, nasada_1.o, same_way: true, limit: {J1Z[0]}..{J1Z[1]} deg, at: {j1:.2f} deg, offset_a: place(origin: [0, 0, 47], z: [0, 0, 1]))')
    A='nasada_1'
    fix('wal_j1','piasta',A,[0,0,-128],args='srodek: 83, dlugosc: 168'); fix('dystans_j1','dystans',A,[0,0,-27]); fix('kolo_j1','kolo_duze',A,[0,0,-22])
    for s,y in (('l',36),('p',-36)): fix(f'profil_1{s}','profil_ramienia',A,[0,y,0],args='rozstaw: l1')
    fix('koncowka_1l','koncowka',A,['l1',0,0],mirror='none'); fix('koncowka_1p','koncowka',A,['l1',0,0],mirror='xz')
    fix('loz_j2g','lozysko',A,['l1',0,30]); fix('loz_j2d','lozysko',A,['l1',0,-5])
    fix('plyta_m2','plyta_silnika',A,['l1 - 130',0,40]); fix('przekl_j2','przekladnia',A,['l1 - 130',0,40]); fix('silnik_j2','silnik_mk3',A,['l1 - 130',0,-15])
    fix('kolo_j2m','kolo',A,['l1 - 130',0,46.05],args='b: 17, pas: 15.4'); fix('pas_j2','pas',A,['l1',0,46.9],x=Xm,args='rozstaw: 130')
    W('\n  // ===== RAMIĘ L2 =====')
    W('  use nasada_2 = part("nasada.part")')
    W(f'  joint j2 = revolute(nasada_1.o, nasada_2.o, same_way: true, limit: -150..150 deg, at: {j2:.2f} deg, offset_a: place(origin: [l1, 0, 64], z: [0, 0, 1]))')
    A='nasada_2'
    fix('wal_j2','piasta',A,[0,0,-73],args='srodek: 28, dlugosc: 113'); fix('dystans_j2','dystans',A,[0,0,-27]); fix('kolo_j2','kolo_duze',A,[0,0,-22])
    for s,y in (('l',36),('p',-36)): fix(f'profil_2{s}','profil_ramienia',A,[0,y,0],args='rozstaw: l2')
    fix('koncowka_2l','koncowka',A,['l2',0,0],args='loz: 32',mirror='none'); fix('koncowka_2p','koncowka',A,['l2',0,0],args='loz: 32',mirror='xz')
    fix('loz_j3g','lozysko',A,['l2',0,30],args='d: 20, dz: 32, b: 7'); fix('loz_j3d','lozysko',A,['l2',0,-5],args='d: 20, dz: 32, b: 7')
    fix('plyta_m3','plyta_silnika',A,['l2 - 150',0,40]); fix('silnik_j3','silnik_mk3',A,['l2 - 150',0,40])
    fix('kolo_j3m','kolo',A,['l2 - 150',0,46],args='dp: 10.19, b: 14, otwor: 5, pas: 7')
    fix('pas_j3','pas',A,['l2',0,50],x=Xm,args='rozstaw: 150, d1: 10.19, d2: 50.93, b: 6, gz: 1.2, gw: 0.4')
    W('\n  // ===== NARZĘDZIE: chwytak 2 + 2 i taca =====')
    W('  use kolnierz = part("kolnierz_j3.part")')
    W(f'  joint j3 = revolute(nasada_2.o, kolnierz.o, same_way: true, limit: -170..170 deg, at: {j3:.2f} deg, offset_a: place(origin: [l2, 0, -66], z: [0, 0, 1]))')
    A='kolnierz'
    fix('wal_j3','piasta',A,[0,0,5],args='dz: 20, dr: 22, di: 14, dol: 63, srodek: 28, dlugosc: 133'); fix('dystans_j3','dystans',A,[0,0,103],args='d: 20.2, dz: 25')
    fix('kolo_j3','kolo_j3',A,[0,0,108],args='kat: 3 deg'); fix('piasta_j3','piasta_j3',A,[0,0,124])
    fix('widelki','widelki',A,[0,0,-45]); A='widelki'
    fix('policzek_l','policzek_l',A,[0,55,0]); fix('policzek_p','policzek_p',A,[0,-50,0]); fix('os_poch','os_pochylenia',A,[-35,0,17],z=Y)
    fix('klocek','klocek_zderzaka',A,[0,0,0])
    W('  // Pochylenie chwytaka: 0 = poziomo, 15 = w dół. Prostuje je popychacz na ostatnich 15 posuwu (tools/pochylenie.py)')
    W('  use korpus = part("korpus_podajnika.part")')
    W('  joint pochylenie = revolute(widelki.os_pochylenia, korpus.os_, same_way: true, limit: 0..15 deg, at: 0 deg)')
    A='korpus'
    fix('belka','profil',A,[139,0,-44],z=X,x=Y,args='dlugosc: 352'); fix('szyna_u','szyna_mgn12',A,[15,10,-34]); fix('napinacz','napinacz',A,[315,0,-44])
    fix('taca_l','zab_tacy',A,[-16,90,-10]); fix('taca_p','zab_tacy',A,[-16,-90,-10])
    fix('przekl_u','przekladnia',A,[-62,20,-41.3],z=Y); fix('silnik_u','silnik_mk3',A,[-62,-35,-41.3],z=Y)
    fix('kolo_um','kolo',A,[-62,26.3,-41.3],z=Y,args='dp: 12.73, b: 12.4, otwor: 8, pas: 9.6')
    fix('rolka_u','kolo',A,[306.5,27.2,-41.3],z=Y,args='dp: 12.73, b: 10.6, otwor: 5, pas: 9.4'); fix('pas_u','pas_posuwu',A,[-62,37,-41.3],args='rozstaw: 368.5')
    W('  use szczeka_d = part("szczeka_dolna.part")')
    W('  joint posuw = prismatic(korpus.posuw, szczeka_d.posuw, same_way: true, limit: 40..292, at: 40)')
    A='szczeka_d'
    fix('nosnik','nosnik_szczek',A,[0,0,0]); fix('popychacz','popychacz',A,[0,0,0])
    fix('wozek_u','wozek_mgn12',A,[0,10,-34]); fix('pinda','pinda',A,[31,72,-3]); fix('serwo','serwo',A,[2,-53.5,-32],z=Ym)
    fix('os_szczek','oska',A,[8,0,-2],z=Y)
    for i,y in ((1,-50),(2,50)): fix(f'guma_d{i}','guma',A,[31,y,-1.5])
    for i,y in ((1,-30),(2,30)): fix(f'sprezyna_{i}','sprezyna',A,[-5,y,-16])
    fix('ciegno','ciegno',A,[-7,-70.5,0])
    W('  use szczeka_g = part("szczeka_gorna.part")')
    W('  // Otwarcie szczęk: 0 = zamknięte sprężynami, 15 stopni = otwarte serwem')
    W('  joint szczeki = revolute(szczeka_d.o, szczeka_g.os_, same_way: true, limit: 0..15 deg, at: 0 deg, offset_a: place(origin: [8, 0, -2], z: [0, -1, 0], x: [1, 0, 0]))')
    for i,y in ((1,-50),(2,50)): fix(f'guma_g{i}','guma','szczeka_g',[31,y,1.5])
    for i,y in ((1,-48),(2,48)): fix(f'oprawka_{i}','oprawka_osi','szczeka_g',[8,y,-2])
    W('  // Płyta w szczękach: przy chwytaniu leży jeszcze płasko na stole, a szczęki są pochylone; kąt znika, gdy ramię odrywa przód płyty')
    W('  use arkusz_r = part("arkusz.part")')
    W('  joint plyta = revolute(szczeka_d.gumka, arkusz_r.o, same_way: true, limit: 0..15 deg, at: 0 deg, offset_b: place(origin: [-20.5, 0, 0.5], z: [0, -1, 0], x: [1, 0, 0]))')
    fix('zaczep_r','zaczep','arkusz_r',[0,0,0]); fix('wydruk_r','wydruk','arkusz_r',[125,0,0.5])

    W('\n  // ===== CZUJNIKI =====')
    W('  // Krańcówki J1 do J3: rolka jedzie po krawędzi koła zębatego, która na połowie obwodu ma promień większy o 4')
    # przełącznik zwrócony do osi obrotu, środek rolki na promieniu 50.9
    s1=50.65+11.6; s2=math.sqrt(50.9**2-8**2)+11.6
    fix('uchwyt_s1','uchwyt_krancowki',C,[-45,0,23.4],x=Xm); fix('kranc_j1','krancowka',C,[round(-s1,2),0,23.4])
    fix('uchwyt_s2','uchwyt_krancowki','nasada_1',['l1 + 37',13,40.4]); fix('kranc_j2','krancowka','nasada_1',[f'l1 + {s2:.2f}',13,40.4],x=Xm)
    fix('uchwyt_s3','uchwyt_krancowki','nasada_2',['l2 + 37',13,40.4]); fix('kranc_j3','krancowka','nasada_2',[f'l2 + {s2:.2f}',13,40.4],x=Xm)
    W('  // Położenie tacy: jedna krańcówka przy 0 stopni, druga przy 15')
    fix('uchwyt_t0','uchwyt_krancowki','widelki',[9,-48,33],z=Ym,x=Zd,args='wysieg: 19, noga_h: 34, s1: 14, s2: 28'); fix('kranc_t0','krancowka','widelki',[9,-44,19],z=Y,x=Zd)
    fix('uchwyt_t15','uchwyt_krancowki','widelki',[-96,0,33],z=Xm,x=Zd,args='wysieg: 19'); fix('kranc_t15','krancowka','widelki',[-92,0,23.2],z=X,x=Zd)
    W('  // Końce osi Z: listwa ramienia prowadnika naciska rolkę')
    for n,z in (('g',357),('d',-487)): fix(f'uchwyt_z{n}','uchwyt_krancowki',B,[160,-165,z],z=X,x=Ym); fix(f'kranc_z{n}','krancowka',B,[160,-179.2,z],z=X,x=Ym)
    W('  // Położenie kolumny: czujnik PINDA z MK3 widzi łeb śruby M6 we fladze każdej stacji; flaga bazowa ma dwie śruby')
    fix('uchwyt_x','uchwyt_x',B,[0,0,-88]); fix('pinda_x','pinda',B,[35,73,-76])
    for n,t in STACJE.items(): fix(f'flaga_{n}','flaga_x','world',[ze_stacji(t)+35,73,'h_blatu - 32'])
    fix('flaga_baza','flaga_x','world',[-1940,73,'h_blatu - 32'])

    W('\n  // ===== PROWADNIKI KABLOWE (pętle narysowane dla położenia początkowego) =====')
    xm=x0+67; xb=(xm-98)/2+1162
    fix('prow_x','prowadnik','world',[-98,100,'h_blatu - 133'],args=f'staly: {xb+98:g}, ruchomy: {xb-xm:g}')
    fix('uchwyt_pz','uchwyt_prowadnika_z',B,[130,-165,-53]); fix('ramie_pz','ramie_prowadnika_z',C,[0,0,0])
    zm=T0-ZR-44-15; zb=(zm-53)/2-206
    fix('prow_z','prowadnik',B,[190,-181,-53],z=Ym,x=Zd,args=f'staly: {-53-zb:g}, ruchomy: {zm-zb:g}')
    fix('uchwyt_us','uchwyt_u_staly','korpus',[206,-20,-44]); fix('uchwyt_ur','uchwyt_u_ruchomy','szczeka_d',[0,0,0])
    um=65; ub=(206+um)/2-71.5
    fix('prow_u','prowadnik','korpus',[206,-31,-52],z=Ym,x=Xm,args=f'staly: {206-ub:g}, ruchomy: {um-ub:g}, r: 18, szer: 14, wys: 14, szer_w: 10, wys_w: 10, podzialka: 15')
    W('\n  // ===== PRZEWODY: tory w tools/kable.py =====')
    kable.dodaj(sys.argv[1],lambda nazwa,plik,n,a:fix(nazwa,plik,n,[0,0,0],args=a))
    W('\n  // ===== ELEMENTY ZŁĄCZNE: tabela w tools/zlaczne.py =====')
    def wstaw(nazwa,plik,n):
        if WST.get(n,('',)*5)[4] in('xz','xy'): p,at,z,x,m=WST[n]; fix(nazwa,plik,p,at,z,x,mirror=m)     # część lustrzana: śruby lustrem w tym samym miejscu
        else: fix(nazwa,plik,n,[0,0,0])
    zlaczne.dodaj(sys.argv[1],wstaw)
    W('\n  // ===== POZYCJE =====')
    def pose(n,x,T,a,u,p=0,pl=0,k=0): W(f'  pose {n} = [os_x: {x:g}, os_z: {T-ZR:g}, j1: {a[0]:.2f} deg, j2: {a[1]:.2f} deg, j3: {a[2]:.2f} deg, posuw: {u:g}, pochylenie: {p:g} deg, plyta: {pl:g} deg, szczeki: {k:g} deg]')
    pose('transport',x0,HB+135,ik(WX,PLYTY['mk4'][3],90),40)
    for n,t in STACJE.items():
        if n in ('polka_2','polka_3'): continue
        o=baza((292+21.5,.5),15.); a=math.radians(15.); r_=n.startswith('regal'); g=(t['y']-20.5*(math.cos(a) if r_ else 1.),t['T']+(20.5*math.sin(a) if r_ else 0)+.5)   # szczęki zaciśnięte na zaczepie
        pose(n,ze_stacji(t),g[1]-o[1],ik(WX,g[0]-o[0],90),292,15,0 if r_ else 15,0 if r_ else 9)
    pr=ik(-600,-195,180)
    pose('gora_400',400,ZR+400,pr,40); pose('dol_400',400,ZR-400,pr,40)
    pose('zasieg_600',850,ZR+250,ik(0,488,90),40); pose('zasieg_tyl_200',400,ZR+100,ik(-560,-200,180),40)
    W('}')
    open(sys.argv[1]+'/main.asm.txt','w').write('\n'.join(out)+'\n')
