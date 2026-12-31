import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'87',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
# Par convention les tensions sont en volts et les courants en ampères.
for nom in ('compact',):
 a=serie(nom,200)
 print(nom,'mode fuite pic apres_SYS marche_min fin_max Vinh_max courant_max ton_ms toff_ms')
 for i in range(10):
  for j in (1e8,1e5,1e4,1e3,100):
   g=[r for r in a if int(r['mode'])==i and float(r['fuite'])==j]
   assert len(g)==4
   print(i,int(j),*[round(f(r[k] for r in g),5) for f,k in zip([max,max,min,max,max,max],'pic apres marche fin grille courant'.split())],*[round(max(r[k] for r in g)*1000,3) for k in ('ton','toff')])
a=serie('coupure',64)
print('coupure en fonctionnement, mode fuite avant_min marche_max fin_max')
for i in range(4):
 for j in (1e8,1e5,1e4,1e3):
  g=[r for r in a if int(r['mode'])==i and float(r['fuite'])==j]
  assert len(g)==4
  print(i,int(j),*[round(f(r[k] for r in g),5) for f,k in zip([min,max,max],'avant marche fin'.split())])
a=serie('prise',144)
print('insertion USB, etat actif pic_max mini_min min_INH max_INH')
for i in (0,1,3,4):
 for j in range(2):
  g=[r for r in a if int(r['etat'])==i and int(r['actif'])==j]
  assert len(g)==18
  print(i,j,*[round(f(r[k] for r in g),5) for f,k in zip([max,min,min,max],'pic mini inhmin inhmax'.split())])
a=serie('seuil',32)
for r in (5100,10000,22000,47000):
 print(r,min(x['marche'] for x in a if float(x['rbas'])==r))
a=serie('pont',192)
for c in sorted({tuple(float(x[k]) for k in ('rappel','capa')) for x in a}):
 g=[r for r in a if tuple(float(r[k]) for k in ('rappel','capa'))==c]
 print(*c,*[round(max(r['expose'] for r in g if float(r['pont'])==p),4) for p in (1e-12,470e-12,1e-9,2.2e-9,3.3e-9,1e-8)])
a=serie('reprise',192)
print("C42_F, fuite_ohm, max EN dès SYS 1,60 V pour 5,10,20,50 us")
for c in sorted({tuple(float(x[k]) for k in ('pont','fuite')) for x in a}):
 g=[r for r in a if tuple(float(r[k]) for k in ('pont','fuite'))==c]
 assert len(g)==16
 print(*c,*[round(max(r['expose'] for r in g if float(r['pente'])==p),4) for p in (5e-6,10e-6,20e-6,50e-6)])
a=serie('panne',32)
print("Etat C42/R42, minimum EN ON à sec, maximum EN OFF fuite 1k, maximum W R27")
for i in range(4):
 g=[r for r in a if int(r['panne'])==i]
 assert len(g)==8
 print(i,min(r['marche'] for r in g if float(r['fuite'])==1e8),max(r['fin'] for r in g if float(r['fuite'])==1e3),max(r['perte'] for r in g))
