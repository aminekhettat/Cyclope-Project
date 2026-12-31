import csv,sys,math
from pathlib import Path
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'98',N)
 log=Path(n+'98.log').read_text()
 assert 'Total elapsed time:' in log and 'failed' not in log.lower() and 'not found' not in log.lower()
 assert all(len(x)==len(a[0]) and all(math.isfinite(float(y)) for k,y in x.items() if k!='banc') for x in a)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
def sel(a,**keys):
 b=[x for x in a if all(float(x[k])==v for k,v in keys.items())]
 assert b
 return b
def bilan(aa):
 good=[x for x in aa if x['abus']<.5]
 print('N',len(aa),'déjà arrêté',len(aa)-len(good),'Q à la lecture trip, puis 42 et 55 ms',*[sum(x[k]>.5 for x in good) for k in ('trip','usb','fin')])
def fen(a,k,s=1):return tuple(sorted(round(f(x[k] for x in a)*s,5) for f in (min,max)))
a=serie('verrou',168)
for r in (.05,10,47,100,150,1000,1e9):
 aa=sel(a,pont=r)
 print(r,'Ω',end=' ');bilan(aa)
 print('  énergie maximale du pont en µJ',fen(aa,'energie',1e6)[1])
for k in ('depart','pointe','statique'):print(k,fen(a,k,1e3))
assert all(x['fin']>=x['trip'] for x in a)
c=serie('commande',120)
for r in (1e9,1e6,470e3,100e3,10e3):
 aa=sel(c,pont=r)
 print('fuite ON',r,'V à 1 ms, en marche, en arrêt, pic mA',fen(aa,'precoce'),fen(aa,'haut'),fen(aa,'bas'),fen(aa,'pic',1000))
 print('  hors plage sur',len(aa),sum(x['precoce']>.35 for x in aa),sum(x['haut']<1 for x in aa),sum(x['bas']>.35 for x in aa))
print('pont de commande sans fuite µA',*[fen(sel(c,pont=1e9),k,-1e6) for k in ('actif','arret')])
a=serie('domaines',128)
bilan(a)
for p in sorted({float(x['pente']) for x in a}):
 print('rampe µs',round(1e6*p),end=' ');bilan(sel(a,pente=p))
for r in (.05,10,47,100,150,1000,1e9):
 aa=sel(lire('verrou98',168),pont=r)
 print('défaut',r,'alarme à 1 ms et 5 ms',*[sum(x[k]>.5 for x in aa) for k in ('rapide','trip')])
for stem,N in [('domaines',128),('verrou',168)]:
 a=lire(stem+'98',N);b=lire('../97-surintensite/'+stem+'97',N)
 for x,y in zip(a,b):
  assert all(x[k]==y[k] for k in ('alim','taille' if stem=='domaines' else 'pont','bouton','coin','pente'))
 print(stem,'arrêts avant injection sur mêmes entrées',sum(x['abus']>.5 for x in b),sum(x['abus']>.5 for x in a))
a=serie('amorce',96)
for p in range(4):
 for r in (.05,100,1e9):
  aa=sel(a,panne=p,pont=r)
  print('amorce',p,r,'Ω',sum(x['fin']>.5 for x in aa),'sur',len(aa),'puissance crête shunt W',fen(aa,'puissance')[1],'sortie V',fen(aa,'sortie'))
for n,q in [('verrou',168),('domaines',128)]:
 a=lire(n+'98',q)
 for r in ([.05,10,47,100,150,1000,1e9] if n=='verrou' else [None]):
  aa=sel(a,pont=r) if r else a
  print(n,r,'V 23ms / 55ms',fen(aa,'avant'),fen(aa,'tension'))
t=serie('temoin',128)
print('Témoin non filtré, mêmes ESR et solveur')
bilan(t)
a=lire('domaines98',128)
for x,y in zip(a,t):assert all(x[k]==y[k] for k in ('alim','taille','coin','bouton','pente'))
assert all(x['abus']<.5 and x['fin']<.5 and x['tension']>3.116 for x in a)
f=lire('verrou98',168)
for x in sel(f,pont=100):
 assert x['abus']<.5 and x['trip']>.5 and x['fin']>.5 and abs(x['tension'])<.01
