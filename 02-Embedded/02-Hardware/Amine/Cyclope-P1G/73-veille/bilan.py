import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('veille73',90)
with open('mesures.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
for i in range(10):
 g=[r for r in a if int(r['scenario'])==i]
 print(i,sum(r['debut']>.4 for r in g),sum(r['marche']>1.2 for r in g),sum(r['fin']<.4 for r in g),sum(r['mini']>1.2 for r in g),*[round(f(r['duree'] for r in g),4) for f in (min,max)])
assert all(r['debut']<.4 and (r['marche']>1.2)==(r['scenario']!='0') for r in a)
for r in a:
 coupe=int(r['scenario']) in (0,2,3,8) or (r['scenario']=='4' and r['wd']=='1.12')
 assert (r['fin']<.4 if coupe else r['mini']>1.2)
b=lire('niveaux73',96)
with open('niveaux.csv','w') as f:
 w=csv.DictWriter(f,b[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(b)
for k in '012':
 for wet in ('1000000','47000','10000','1000'):
  g=[r for r in b if r['fail']==k and r['wet']==wet]
  assert len(g)==8
  print(k,wet,sum(min(r['repos'],r['actif'],r['retour'])>0 and r['iw']<.0012 for r in g),round(min(min(r['repos'],r['actif'],r['retour']) for r in g),4),round(1000*max(r['iw'] for r in g),3))
