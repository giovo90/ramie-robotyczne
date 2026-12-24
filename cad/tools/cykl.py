"""Trajektorie robota. Stan: x bazy, T wysokość spodu arkusza, (wx, wy) przegub J3 względem bazy, phi kierunek tacy, u posuw."""
from zloz import ik,WX,WY,WYR,DRUK,REGAL,POLKI,ZR,T_ST
IN,OUT=40,292; OPUSC=12      # OPUSC: zejście kołków pod stopkę
def S(x,T,u=IN,wy=WYR,wx=WX,phi=90): return dict(x=x,T=T,u=u,wx=wx,wy=wy,phi=phi)
def q(s):
    a=ik(s['wx'],s['wy'],s['phi']); return dict(os_x=s['x'],os_z=s['T']-ZR,j1=a[0],j2=a[1],j3=a[2],posuw=s['u'])
def pobierz(x,T,opis,co,lift=12):
    d=T-OPUSC
    return [(f'Dojazd: {opis}',S(x,d),2.5,None),('Wysunięcie tacy',S(x,d,wy=WY),1.0,None),('Zabierak pod stopkę',S(x,d,OUT,WY),2.0,None),
     ('Kołki w stopkę',S(x,T,OUT,WY),0.8,None),('Uniesienie przodu arkusza',S(x,T+lift,OUT,WY),0.8,co),('Ściągnięcie na tacę',S(x,T+lift,IN,WY),3.5,co),('Cofnięcie tacy',S(x,T+lift,IN),1.0,co)]
def odloz(x,T,opis,co,lift=8):
    return [(f'Przejazd: {opis}',S(x,T+lift),4.0,co),('Dosunięcie tacy',S(x,T+lift,wy=WY),1.0,co),('Wsunięcie arkusza',S(x,T+lift,OUT,WY),3.5,co),
     ('Opuszczenie arkusza',S(x,T,OUT,WY),0.8,co),('Zwolnienie stopki',S(x,T-OPUSC,OUT,WY),0.8,None),('Powrót zabieraka',S(x,T-OPUSC,IN,WY),2.0,None),('Cofnięcie tacy',S(x,T-OPUSC),1.0,None)]
def cykl(d=3,p=0,k=1):
    a,b,r=DRUK[d]-WX,POLKI[p]-WX,REGAL-WX; TR=978+25*k
    return [('Gotowość',S(a,T_ST-OPUSC),0,None)]+pobierz(a,T_ST,f'drukarka {d+1}','brudny')+odloz(b,T_ST,f'półka {p+1}','brudny')\
      +pobierz(r,TR,f'regał, poziom {k+1}','czysty',lift=1)+odloz(a,T_ST,f'drukarka {d+1}','czysty',lift=12)
PASS=dict(wx=600,wy=-165,phi=0)
def przejazd400(x=100):
    p=ik(600,-165,0); a=q(S(x,ZR+400)); 
    P=lambda T:dict(os_x=x,os_z=T-ZR,j1=p[0],j2=p[1],j3=p[2],posuw=IN)
    return [('Taca nad blatem',q(S(x,ZR+110)),0,'brudny'),('Wyjazd na +400',a,4,'brudny'),('Obrót ramienia przed krawędź blatu',P(ZR+400),3,'brudny'),('Zjazd na -400',P(ZR-400),7,'brudny'),('Powrót na +400',P(ZR+400),7,'brudny')]
def droga(kroki,n,laczny=False):
    """Kolejne położenia osi między krokami; n = liczba podziałów kroku albo funkcja czasu"""
    f=lambda s:q(s) if 'phi' in s else s
    for (na,a,*_),(nb,b,t,co) in zip(kroki,kroki[1:]):
        m=n(t) if callable(n) else n
        for i in range(1,m+1):
            s=i/m; s=s*s*(3-2*s); yield nb,co,s,f({k:a[k]+(b[k]-a[k])*s for k in a})
