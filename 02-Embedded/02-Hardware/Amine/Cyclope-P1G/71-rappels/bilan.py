import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('rappels71',144)
with open('mesures.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
for v in '012':
 for wet in ('1000000','47000','10000','1000'):
  g=[r for r in a if r['version']==v and r['wet']==wet]
  assert len(g)==12
  keys=['repos','retour','entree','commande','lecture']
  print(v,wet,sum(all(r[k]>0 for k in keys) for r in g),*[round(min(r[k] for r in g)*1000,1) for k in keys],round(max(r['courant'] for r in g)*1000,3))
