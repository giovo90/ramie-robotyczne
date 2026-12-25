#!/usr/bin/env python3
"""Kontrola kolizji 3D na pełnych siatkach. Użycie: kolizje.py built.json main.asm.txt [--ugiecie=surowe|regulacja] [--tylko=wyrażenie]
--ugiecie: każda grupa robota jest przesunięta i obrócona o ugięcie z ramka.py przy największym obciążeniu: ciężar własny z pełzaniem,
ładunek 1.48 kg x 1.25, przy odrywaniu 18 N x 1.25 na szczękach. surowe = bez żadnej regulacji; regulacja = wysokość nauczona na stacji
bez ładunku, śruby prostowania i 15 stopni ustawione tak, że pusta taca jest pozioma, program dodaje w osi Z poprawkę na ładunek 0.9 kg
(rzeczywisty jest między samą płytą 0.48 kg a 1.48 kg)"""
import sys,os,re as rx
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
from multiprocessing import Pool
from robot import *
from cykl import *
r=Robot(sys.argv[1],sys.argv[2])
NIES=['zaczep_r']; ZAWSZE=('arkusz_r','wydruk_r','prow_x','prow_z','prow_u','k_narzedzie','k_kranc_t15')   # prowadniki i luźne pętle przy osi pochylenia gną się, w modelu stoją      # płytę i wydruk zastępują bryły największych gabarytów
NIE=lambda t:[n for n in PLYTY if n!=t]
# płyta i największy wydruk dla każdej drukarki
def pudlo(x0,x1,b,z0,z1): return np.array([[x,y,z] for x in(x0,x1) for y in(-b,b) for z in(z0,z1)],float),np.array([[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]])
def gabaryt(n,b,g,h):
    A,B=pudlo(0,g,b/2,.02,.5),pudlo(5,g-4,min(b/2-5,162),.6,h)
    r.shape['pl_'+n]=A; k='pla_'+n; r.body[k]='pl_'+n; r.grupa[k]='plyta'; r.M0[k]=r.M0['arkusz_r'].copy()   # sama czysta płyta
    r.shape['box_'+n]=(np.vstack([A[0],B[0]]),np.vstack([A[1],B[1]+8])); k='gab_'+n; r.body[k]='box_'+n; r.grupa[k]='plyta'; r.M0[k]=r.M0['arkusz_r'].copy()
HMAX={'mk4':180.,'x1':180.,'h2d':200.}      # największa wysokość wydruku, granice sprawdza wysokosc.py
for n_,(b_,g_,*_) in PLYTY.items(): gabaryt(n_,b_,g_,HMAX[n_])
GAB=[a+n for n in PLYTY for a in('gab_','pla_')]
# stół istnieje i nie ma go w modelu, ale kolizje z nim trzeba sprawdzić
A_,B_=pudlo(-2600,2600,450.,-16.,16.); r.shape['blat']=(A_,B_); r.body['blat']='blat'; r.grupa['blat']='stale'; r.M0['blat']=np.array([[1,0,0,0],[0,1,0,450],[0,0,1,ZR],[0,0,0,1.]])
TRYB=next((a.split('=')[1] for a in sys.argv if a.startswith('--ugiecie=')),None)
if TRYB:
    import ramka; RAM=ramka.Model(*sys.argv[1:3])
    def nachyl(D,q_): a=math.radians(q_['j1']+q_['j2']+q_['j3']); e=np.array([math.cos(a),math.sin(a),0]); return -float((D[:3,:3]@e)[2])     # opadanie przodu tacy [rad]
    q_=ramka.pozycje()['przejazd z płytą H2D']; NAST=nachyl(RAM.ruch(*RAM.licz(q_,0))['plyta'],q_)
ODR=('Zaciśnięcie szczęk','Odrywanie przodu płyty','Opuszczenie przodu płyty','Otwarcie szczęk','Uniesienie płyty','Postawienie tylnej krawędzi')      # płyta leży jeszcze na podporze
def ruchy(q_,niesie,nb,typ):
    T=r.T(q_)
    if not TRYB: return T
    gl=PLYTY[typ][1]; odr=nb in ODR; czysta=niesie=='czysty'; lad=dict(lad=(.48 if czysta else 1.48) if niesie and not odr else 0,mn=1.25,zryw=22.5 if odr and niesie and not czysta else 0)
    if TRYB=='regulacja':
        u,X,W=RAM.licz(q_,(.48 if czysta else .9) if niesie and not odr else 0,gl,zryw=12. if odr and niesie and not czysta else 0); D=RAM.ruch(u,X,W); p=RAM.szcz if q_['posuw']>IN+20 else RAM.pl; dz=p[2]-(D['plyta']@np.r_[p,1])[2]
        a=math.radians(q_['j1']+q_['j2']+q_['j3']); o=(T['j3']@r.M0['widelki']@np.array([-35,0,17,1]))[:3]; R=np.eye(4); R[:3,:3]=rot((math.sin(a),-math.cos(a),0),math.degrees(NAST)); R[:3,3]=o-R[:3,:3]@o
        dz-=float((R@np.r_[p,1])[2]-p[2])
    u,X,W=RAM.licz(q_,gl=gl,**lad); D=RAM.ruch(u,X,W)
    for g,M in D.items():
        if TRYB=='regulacja' and g in('pochylenie','posuw','szczeki','plyta'): M=M@R
        if TRYB=='regulacja' and g!='os_x': M=M.copy(); M[2,3]+=dz
        T[g]=M@T[g]
    return T
SB={n:r.bb(n,np.eye(4)) for n in r.body if r.grupa[n]=='stale'}
def pary(q_,niesie,skip,styk,nb='',typ='h2d'):
    T=ruchy(q_,niesie,nb,typ); bb={}; act=[n for n in r.body if n not in skip and (niesie or n not in NIES+GAB)]
    for n in act:
        g=r.grupa[n]
        bb[n]=SB[n] if g=='stale' else r.bb(n,T[g]); 
        if g!='stale' or n not in r.obj: r.place(n,T[g])
    mov=[n for n in act if r.grupa[n]!='stale']; out=[]
    for i,a in enumerate(mov):
        for b in mov[i+1:]+[n for n in act if r.grupa[n]=='stale']:
            if r.grupa[a]==r.grupa[b] or (a,b) in styk or (b,a) in styk: continue
            if (bb[a][0]>bb[b][1]).any() or (bb[b][0]>bb[a][1]).any(): continue
            res=fcl.CollisionResult(); fcl.collide(r.fcl(a),r.fcl(b),fcl.CollisionRequest(num_max_contacts=10,enable_contact=True),res)
            if res.is_collision: out.append((a,b,max(c.penetration_depth for c in res.contacts),tuple(np.round(res.contacts[0].pos).tolist())))
    return out
def z_zasady(a,b,nb):
    """Styki, które w trybie z ugięciem są pracą mechanizmu, a nie kolizją"""
    m=lambda x,y:any(rx.match(x,u) and rx.match(y,v) for u,v in((a,b),(b,a)))
    if m('wozek_[gd]|rolka_x|kolo_x','szyna_[gd]|listwa|pas_x'): return True      # wiszą na tej samej krawędzi blatu, uginają się razem z nią
    if m('sruba_z','nakretka'): return True      # nakrętka prowadzi się na śrubie
    if m('kolo_j(\\d)$','kranc_j\\d$') or m('korpus$','kranc_t|zl_opor15'): return True      # rolka krańcówki na krzywce, korpus oparty na śrubach 15 stopni
    # płyta leży na podporze: chwytanie, odrywanie i dosiadanie tylnej krawędzi
    return m('gab_|pla_|zaczep_r','mk4_|x1$|h2d$|polka_') and nb in ODR
TRYB_,TRYB=TRYB,None
q0=dict(r.q0); STYK={(a,b) for a,b,*_ in pary(q0,True,ZAWSZE+tuple(GAB),set())}|{('ciegno','szczeka_g'),('drzwi_x1','x1'),('drzwi_h2d','h2d')}   # cięgno idzie razem ze szczęką, w modelu stoi
TRYB=TRYB_
def zad(arg):
    nazwa,typ,kroki,skip,dod,n=arg; zle={}; k=0; skip=tuple(skip)+ZAWSZE+tuple(a+x for x in PLYTY for a in('gab_','pla_') if x!=typ)
    for nb,co,s,q_ in droga(kroki,n):
        k+=1
        for a,b,d,p in pary(q_,co,skip+(('gab_' if co=='czysty' else 'pla_')+typ,),STYK|dod,nb,typ):
            if TRYB and z_zasady(a,b,nb): continue
            key=(nb,a,b)
            if key not in zle or d>zle[key][0]: zle[key]=(round(d,2),p,round(s,2))
    return nazwa,k,zle
MAG={'mk4_1':'m1','x1':'x1','h2d':'h2d'}
if __name__=='__main__':
    print('Pary stykające się z zasady (łożyska, taca, szczęki):',', '.join('/'.join(s) for s in sorted(STYK)))
    Z=[]; ps=lambda t:(f'arkusz_{t}',f'zaczep_{t}')
    # styk płyty z podporą w miejscu docelowym; komory X1 i H2D bez wyjątków
    def cel(*n): return {(a+t,b) for t in PLYTY for b in n for a in('gab_','pla_')}
    REG={'regal':('regal_l','regal_p'),'regal_h':('regal_h_l','regal_h_p')}
    for d,po,re in(('mk4_1','polka_1','regal'),('mk4_2','polka_2','regal'),('x1','polka_3','regal'),('h2d','polka_4','regal_h'),('mk4_1','polka_4','regal')):
        typ=STACJE[d]['ark']; c=wymiana(d,po,re); i=[j for j,x in enumerate(c) if 'Dojazd: regał' in x[0]][0]; ob=ps(MAG[d]) if d in MAG else (); p4=ps('p4')+('wydruk_p4',) if po=='polka_4' else ()
        nz=[x for x in(d,) if x.startswith('mk4')]
        Z.append((f'{d} -> {po}',typ,c[:i],ob+p4,cel(po),12)); Z.append((f'{re} -> {d}',typ,c[i-1:],ob+p4+ps('r1' if re=='regal' else 'h1'),cel(*REG[re]),12))
    for x in (-1700,400,2100): Z.append((f'Przejazd +-400 mm z płytą H2D, baza x={x}','h2d',przejazd400(x),(),set(),40))
    stat=lambda n,s:(n,'mk4',[(n,s,0,None),(n,s,0,'brudny')],(),set(),1)
    Z.append(stat('Zasięg 600 mm w głąb, T=+250',S(850,ZR+250,wx=0,wy=488))); Z.append(stat('Zasięg 200 mm do tyłu',S(400,ZR+100,wx=-560,wy=-200,phi=180)))
    f=next((a.split('=')[1] for a in sys.argv if a.startswith('--tylko=')),''); Z=[z for z in Z if rx.search(f,z[0])]
    ok=True
    with Pool(4) as pool:
        for nazwa,k,zle in pool.imap(zad,Z):
            print(f'{nazwa}: {k} położeń, kolizje: {len(zle)}',flush=True); ok&=not zle
            for kk,v in zle.items(): print('    ',*kk,*v)
    print('WYNIK:','bez kolizji' if ok else 'są kolizje'); sys.exit(not ok)
