#!/usr/bin/env python3
"""Składa main.asm.txt z tabeli części. Użycie: zloz.py KATALOG_PROJEKTU"""
import math, sys
L=320.0; J1Y=-110.0
def ik(wx,wy,phi,elbow=1):
    dx,dy=wx,wy-J1Y; r=math.hypot(dx,dy); c=(r*r-2*L*L)/(2*L*L)
    assert abs(c)<=1,(wx,wy)
    j2=elbow*math.acos(c); j1=math.atan2(dy,dx)-math.atan2(L*math.sin(j2),L+L*math.cos(j2))
    j1,j2=math.degrees(j1),math.degrees(j2); return j1,j2,phi-j1-j2
WX,WY=150.0,23.5          # punkt przegubu J3 przy stacji, względem bazy
WYR=-12.0                 # to samo w przejeździe: końce tacy mijają stopki arkuszy
T_ST=978.0                # wysokość arkusza na stacjach
ZR=874.0                  # środek grubości blatu
DRUK=[-1950,-1400,-850,-300]; REGAL=700; POLKI=[1150,1450,1750,2050]
if __name__=='__main__':
    out=[]; W=out.append
    W('''partdown 2
// Robot SCARA na szynie dla czterech drukarek MK4
// Układ: x wzdłuż stołu (0 = środek), y w głąb od przedniej krawędzi, z od podłogi, wymiary w mm
// Płaszczyzna robocza T = spód arkusza. Oś Z = 0, gdy T leży w połowie grubości blatu
assembly "Robot na szynie dla 4 drukarek MK4" {
  param l1: length = 320 in 260..380 "Długość ramienia L1"
  param l2: length = 320 in 260..380 "Długość ramienia L2"
  // why: wysokość blatu 890 podana przez użytkownika
  param h_blatu: length = 890 in 700..1000 "Wysokość wierzchu blatu"
  // rough: położenie nóg przyjęte, użytkownik podał tylko, że są w głębi
  param wneka_nog: length = 250 in 150..500 "Cofnięcie nóg od krawędzi"
''')
    def fix(name,part,parent,at,z='0, 0, 1',x='1, 0, 0',args='',mirror=''):
        a=(', '+args if args else '')+(f', mirror: {mirror}' if mirror else '')
        W(f'  use {name} = part("{part}.part"{a})')
        orient='' if (z,x)==('0, 0, 1','1, 0, 0') else f'z: [{z}], x: [{x}]'
        orient=orient or 'z: [0, 0, 1]'
        o='[%s]'%', '.join(str(v) for v in at)
        if parent=='world':
            W(f'  frame m_{name} = place(origin: {o}, {orient})')
            W(f'  joint j_{name} = fixed(m_{name}, {name}.o, same_way: true)')
        elif all(v==0 for v in at) and orient=='z: [0, 0, 1]':
            W(f'  joint j_{name} = fixed({parent}.o, {name}.o, same_way: true)')
        else:
            W(f'  joint j_{name} = fixed({parent}.o, {name}.o, same_way: true, offset_a: place(origin: {o}, {orient}))')
    X='1, 0, 0'; Y='0, 1, 0'; Zd='0, 0, -1'
    W('  // ===== STÓŁ I SZYNY =====')
    fix('blat','blat','world',[0,0,'h_blatu - 16'])
    for i,x in enumerate((-2400,-800,800,2400),1):
        fix(f'noga_p{i}','noga','world',[x,'wneka_nog + 35',0],args='wysokosc: h_blatu - 32')
        fix(f'noga_t{i}','noga','world',[x,850,0],args='wysokosc: h_blatu - 32')
    W('  // why: złącza odcinków szyn są przesunięte, żeby górne i dolne nie wypadły w jednym miejscu')
    fix('szyna_g1','szyna_x','world',[-2500,30,'h_blatu'],args='dlugosc: 3000')
    fix('szyna_g2','szyna_x','world',[500,30,'h_blatu'],args='dlugosc: 2000')
    fix('szyna_d1','szyna_x','world',[-500,30,'h_blatu - 32'],z=Zd,x='-1, 0, 0',args='dlugosc: 2000')
    fix('szyna_d2','szyna_x','world',[2500,30,'h_blatu - 32'],z=Zd,x='-1, 0, 0',args='dlugosc: 3000')
    fix('pas_x','pas_x','world',[0,57.5,'h_blatu'])
    fix('kotwa_p','kotwa_pasa','world',[2502,0,'h_blatu'])
    fix('kotwa_l','kotwa_pasa','world',[-2502,0,'h_blatu'],mirror='yz')
    fix('koryto_l','koryto','world',[-1250,110,'h_blatu - 32'],args='dlugosc: 2500')
    fix('koryto_p','koryto','world',[1250,110,'h_blatu - 32'],args='dlugosc: 2500')
    W('\n  // ===== STACJE =====')
    for i,x in enumerate(DRUK,1): fix(f'mk4_{i}','drukarka','world',[x,570,'h_blatu'])
    def ark(n,x,z):
        fix(f'arkusz_{n}','arkusz','world',[x,345,z],x=Y)
        fix(f'stopka_{n}','stopka',f'arkusz_{n}',[0,0,0]); fix(f'nakladka_{n}','nakladka',f'arkusz_{n}',[0,0,0])
    for i,x in enumerate(DRUK,1):
        if i!=3: ark(f'm{i}',x,'h_blatu + 88')
    fix('regal_l','regal_bok','world',[REGAL-133.5,345,'h_blatu'],x=Y,mirror='none')
    fix('regal_p','regal_bok','world',[REGAL+133.5,345,'h_blatu'],x=Y,mirror='xz')
    fix('regal_d','regal_lacznik','world',[REGAL,588,'h_blatu'],x=Y)
    fix('regal_g','regal_lacznik','world',[REGAL,588,'h_blatu + 236'],x=Y)
    for k in (1,2,3,4,5,6,7): ark(f'r{k}',REGAL,f'h_blatu + {88+25*k}')
    for i,x in enumerate(POLKI,1): fix(f'polka_{i}','polka','world',[x,345,'h_blatu'],x=Y)
    ark('p4',POLKI[3],'h_blatu + 88'); fix('wydruk_p4','wydruk','arkusz_p4',[125,0,0.5])
    W('\n  // ===== BAZA: oś X =====')
    W('  frame tor_x = place(origin: [0, 0, h_blatu + 28], z: [1, 0, 0], x: [0, 1, 0])')
    W('  use plyta_g = part("plyta_x.part")')
    x0=DRUK[2]-WX
    W(f'  joint os_x = prismatic(tor_x, plyta_g.ox, same_way: true, limit: -2150..2480, at: {x0:g})')
    B='plyta_g'
    fix('wozek_g1','wozek_hgh15',B,[-235,30,-28]); fix('wozek_g2','wozek_hgh15',B,[-35,30,-28])
    fix('wozek_d1','wozek_hgh15',B,[-235,30,-60],z=Zd); fix('wozek_d2','wozek_hgh15',B,[-35,30,-60],z=Zd)
    fix('plyta_d','plyta_x',B,[0,0,-98])
    fix('siodlo_g','siodlo',B,[0,0,10]); fix('siodlo_d','siodlo',B,[0,0,-188])
    fix('wspornik_x','wspornik_x',B,[0,0,10]); fix('silnik_x','silnik_x',B,[-306,36,22],z=Y)
    fix('kolo_x','kolo',B,[-306,48.5,22],z=Y,args='dp: 31.83, b: 18, otwor: 8, pas: 16')
    fix('rolka_x1','lozysko',B,[-334,50,-13],z=Y,args='d: 5, dz: 22, b: 15')
    fix('rolka_x2','lozysko',B,[-278,50,-13],z=Y,args='d: 5, dz: 22, b: 15')
    for k,y in (('p',-115),('t',-55)): fix(f'profil_k{k}','profil',B,[-130,y,-54],args='dlugosc: 1060')
    fix('blacha_kp','blacha_kolumny',B,[-110,-85,-54]); fix('blacha_kt','blacha_kolumny',B,[-155,-85,-54])
    fix('szyna_z','szyna_z',B,[-105,-85,-54])
    fix('glowica_zg','glowica_z_gora',B,[-125,-85,476]); fix('glowica_zd','glowica_z_dol',B,[-125,-85,-584])
    fix('sruba_z','sruba_tr12',B,[-85,-156,-54])
    fix('loz_zg','lozysko',B,[-85,-156,476],args='d: 12, dz: 28, b: 8'); fix('loz_zd','lozysko',B,[-85,-156,-592.5],args='d: 12, dz: 28, b: 8')
    fix('sprzeglo','pierscien',B,[-85,-156,488.5],args='d: 12.1, dz: 22, b: 25')
    fix('silnik_z','silnik_mk3',B,[-85,-156,526],z=Zd)
    fix('szafka','szafka',B,[-155,-85,116])
    W('\n  // ===== OŚ Z: wartość to położenie płaszczyzny roboczej względem środka blatu =====')
    W('  use plyta_z = part("plyta_z.part")')
    W(f'  joint os_z = prismatic(plyta_g.o, plyta_z.o, same_way: true, limit: -400..400, at: {T_ST-ZR+8:g}, offset_a: place(origin: [0, -110, -44], z: [0, 0, 1]))')
    C='plyta_z'
    for k,z in (('zd',-60),('zg',40)): fix(f'wozek_{k}','wozek_hgh15',C,[-105,25,z],z=X,x='0, 0, 1')
    fix('korpus_j1','korpus_j1',C,[0,0,0]); fix('oprawa_nakretki','oprawa_nakretki',C,[0,0,0]); fix('nakretka','nakretka_tr12',C,[-85,-46,-42],z=Zd)
    fix('loz_j1g','lozysko',C,[0,0,16]); fix('loz_j1d','lozysko',C,[0,0,-50])
    fix('przekl_j1','przekladnia',C,[0,-80,15]); fix('silnik_j1','silnik_mk3',C,[0,-80,-40])
    fix('kolo_j1m','kolo',C,[0,-80,25.5])
    fix('pas_j1','pas',C,[0,0,29],x='0, -1, 0',args='rozstaw: 80')
    W('\n  // ===== RAMIĘ L1 =====')
    j1,j2,j3=ik(WX,WYR,90)
    W('  use nasada_1 = part("nasada.part")')
    W(f'  joint j1 = revolute(plyta_z.o, nasada_1.o, same_way: true, limit: -95..100 deg, at: {j1:.2f} deg, offset_a: place(origin: [0, 0, 47], z: [0, 0, 1]))')
    A='nasada_1'
    fix('wal_j1','piasta',A,[0,0,-105],args='dlugosc: 145'); fix('kolo_j1','kolo_duze',A,[0,0,-22.5]); fix('pierscien_j1','pierscien',A,[0,0,-105.5])
    for s,y in (('l',36),('p',-36)): fix(f'profil_1{s}','profil_ramienia',A,[0,y,0],args='rozstaw: l1')
    fix('koncowka_1','koncowka',A,['l1',0,0])
    fix('loz_j2g','lozysko',A,['l1',0,33]); fix('loz_j2d','lozysko',A,['l1',0,0])
    fix('plyta_m2','plyta_silnika',A,['l1 - 130',0,40]); fix('przekl_j2','przekladnia',A,['l1 - 130',0,40]); fix('silnik_j2','silnik_mk3',A,['l1 - 130',0,-15])
    fix('kolo_j2m','kolo',A,['l1 - 130',0,46.05],args='b: 17, pas: 15.4'); fix('pas_j2','pas',A,['l1',0,46.9],x='-1, 0, 0',args='rozstaw: 130')
    W('\n  // ===== RAMIĘ L2 =====')
    W('  use nasada_2 = part("nasada.part")')
    W(f'  joint j2 = revolute(nasada_1.o, nasada_2.o, same_way: true, limit: -150..150 deg, at: {j2:.2f} deg, offset_a: place(origin: [l1, 0, 64], z: [0, 0, 1]))')
    A='nasada_2'
    fix('wal_j2','piasta',A,[0,0,-72],args='dlugosc: 112'); fix('kolo_j2','kolo_duze',A,[0,0,-22]); fix('pierscien_j2','pierscien',A,[0,0,-72.5])
    for s,y in (('l',36),('p',-36)): fix(f'profil_2{s}','profil_ramienia',A,[0,y,0],args='rozstaw: l2')
    fix('koncowka_2','koncowka',A,['l2',0,0],args='loz: 32')
    fix('loz_j3g','lozysko',A,['l2',0,33],args='d: 20, dz: 32, b: 7'); fix('loz_j3d','lozysko',A,['l2',0,0],args='d: 20, dz: 32, b: 7')
    fix('plyta_m3','plyta_silnika',A,['l2 - 150',0,40]); fix('silnik_j3','silnik_mk3',A,['l2 - 150',0,40])
    fix('kolo_j3m','kolo',A,['l2 - 150',0,46],args='dp: 10.19, b: 14, otwor: 5, pas: 7')
    fix('pas_j3','pas',A,['l2',0,50],x='-1, 0, 0',args='rozstaw: 150, d1: 10.19, d2: 50.93, b: 6, g: 1.4')
    W('\n  // ===== NARZĘDZIE: podajnik arkuszy =====')
    W('  use kolnierz = part("kolnierz_j3.part")')
    W(f'  joint j3 = revolute(nasada_2.o, kolnierz.o, same_way: true, limit: -170..170 deg, at: {j3:.2f} deg, offset_a: place(origin: [l2, 0, -66], z: [0, 0, 1]))')
    A='kolnierz'
    fix('wal_j3','piasta',A,[0,0,5],args='dz: 20, di: 12, dlugosc: 132'); fix('kolo_j3','kolo_j3',A,[0,0,110.6])
    fix('korpus','korpus_podajnika',A,[0,0,-45]); A='korpus'
    fix('belka','profil',A,[139,0,-44],z=X,x=Y,args='dlugosc: 352'); fix('szyna_u','szyna_mgn12',A,[15,10,-34]); fix('napinacz','napinacz',A,[315,0,-44])
    fix('taca_l','zab_tacy',A,[-16,90,-10]); fix('taca_p','zab_tacy',A,[-16,-90,-10])
    fix('silnik_u','silnik_mk3',A,[-62,20,-40],z=Y); fix('kolo_um','kolo',A,[-62,25,-40],z=Y,args='dp: 10.19, b: 10, otwor: 5, pas: 6.6')
    fix('rolka_u','kolo',A,[307,26.2,-40],z=Y,args='dp: 8.6, b: 7.2, otwor: 4, pas: 6.4'); fix('pas_u','pas_posuwu',A,[-62,33,-40],args='rozstaw: 369')
    W('  use zabierak = part("zabierak.part")')
    W('  joint posuw = prismatic(korpus.posuw, zabierak.posuw, same_way: true, limit: 40..292, at: 40)')
    A='zabierak'
    fix('wozek_u','wozek_mgn12',A,[0,10,-34]); fix('kolek_1','kolek',A,[17,50,-15]); fix('kolek_2','kolek',A,[17,-50,-15]); fix('pinda','pinda',A,[17,-34,-18])
    fix('arkusz_r','arkusz',A,[29.7,0,0]); fix('stopka_r','stopka','arkusz_r',[0,0,0]); fix('nakladka_r','nakladka','arkusz_r',[0,0,0]); fix('wydruk_r','wydruk','arkusz_r',[125,0,0.5])
    W('\n  // ===== POZYCJE =====')
    def pose(n,x,T,a,u): W(f'  pose {n} = [os_x: {x:g}, os_z: {T-ZR:g}, j1: {a[0]:.2f} deg, j2: {a[1]:.2f} deg, j3: {a[2]:.2f} deg, posuw: {u:g}]')
    st=ik(WX,WY,90)
    pose('transport',x0,T_ST+8,ik(WX,WYR,90),40)
    pose('chwyt_mk4_1',DRUK[0]-WX,T_ST,st,292); pose('chwyt_mk4_4',DRUK[3]-WX,T_ST,st,292)
    pose('regal',REGAL-WX,T_ST,st,292); pose('odlozenie',POLKI[0]-WX,T_ST,st,292)
    pr=ik(600,-165,0)
    pose('gora_400',0,ZR+400,pr,40); pose('dol_400',0,ZR-400,pr,40)
    pose('zasieg_600',250,ZR+250,ik(0,529,90),40); pose('zasieg_tyl_200',0,ZR+100,ik(560,-200,0),40)
    W('}')
    open(sys.argv[1]+'/main.asm.txt','w').write('\n'.join(out)+'\n')
