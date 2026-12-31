import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'85',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
# Par convention les tensions sont en volts et les courants en ampères.
for nom in ('local','compact'):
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
a=serie('batterie',128)
print('arrivée tardive SYS, fuite retard_us pic_max expose_max nb_>0,4 nb_>1,2 risque_us retour_mA avant_max fin_max')
for j in (1e8,1e4,1e3,100):
 for i in (0,100,500,2000):
  g=[r for r in a if round(float(r['lag'])*1e6)==i and float(r['fuite'])==j]
  assert len(g)==8
  print(int(j),i,*[round(max(r[k] for r in g),4) for k in ('pic','expose')],*[sum(r['expose']>v for r in g) for v in (.4,1.2)],*[round(max(r[k] for r in g)*m,5) for k,m in [('risque',1e6),('retour',1000),('avant',1),('fin',1)]])
a=serie('coupure',64)
assert all(r['avant']>1.2 for r in a)
assert all(r['fin']<.116 and r['reprise']<.116 for r in a)
assert all(r['marche']<.4 for r in a if int(r['mode'])>=2)
print('64 séquences démarrées. Max EN entre 14 et 18 ms',max(r['fin'] for r in a))
