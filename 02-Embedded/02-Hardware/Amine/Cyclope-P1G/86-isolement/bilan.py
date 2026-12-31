import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'86',N)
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
a=serie('balayage',144)
for c in sorted({(x['capa'],x['iso'],x['pente']) for x in a}):
 g=[r for r in a if (r['capa'],r['iso'],r['pente'])==c]
 print(*c,*[round(max(r[k] for r in g),6) for k in ('pic','uvmax','expose','retour','avant')])
a=serie('vitesse',108)
for c in sorted({tuple(x[k] for k in ('rappel','amort','capa')) for x in a}):
 g=[r for r in a if tuple(r[k] for k in ('rappel','amort','capa'))==c]
 print(*c,*[round(max(r['expose'] for r in g if float(r['pente'])==p),4) for p in (5e-6,20e-6,50e-6)],round(max(r['pointe'] for r in g),4))
a=serie('defaut',48)
print("D5 panne, fuite, marche min/max, fin max")
for i in range(4):
 for j in (1e8,1e3):
  g=[r for r in a if int(r['panne'])==i and float(r['fuite'])==j]
  assert len(g)==6
  print(i,int(j),*[round(f(r[k] for r in g),5) for f,k in zip([min,max,max],'marche marche fin'.split())])
