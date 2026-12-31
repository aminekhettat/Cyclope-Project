import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'89',N)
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
for n,N in [('reprise',162),('creux',144)]:
 a=serie(n,N)
 print(n,'palier ou délai, retard VBUS, EN max quand SYS>1,6 et >1,2')
 for c in sorted({(float(x.get('fond',x.get('lag'))),float(x['retard'])) for x in a}):
  g=[r for r in a if (float(r.get('fond',r.get('lag'))),float(r['retard']))==c]
  print(*c,max(r['expose'] for r in g),max(r['uvmax'] for r in g))
a=serie('panne',32)
for i in range(4):
 g=[r for r in a if int(r['panne'])==i]
 print(i,min(r['marche'] for r in g),max(r['fin'] for r in g),max(r['perte'] for r in g))
a=serie('retour',72)
for r in a:
 if int(r['panne'])==0 and ((int(r['actif'])==1 and float(r['haut'])==5.25) or (int(r['actif'])==0 and float(r['haut'])==4.4)):
  print('retour',*[r[k] for k in ('actif','charge','sysmax','busmax','isys','ibus','borne')])
