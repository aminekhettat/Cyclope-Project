import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n,N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
a=serie('liberation72',432)
for r in a:
 if r['state']=='1':assert r['marge']<0
 else:
  p=float(r['rp'])*(.99 if r['state']=='2' else 1.01)
  g=1/float(r['weak'])+1/float(r['wet'])
  u=(float(r['rail'])*g+2e-6)/(1/p+g)
  assert abs(u-r['libre'])<.0001
for p in ('4700','2200','1500','1330'):
 for wet in ('1000000','47000','10000','1000'):
  g=[r for r in a if r['rp']==p and r['wet']==wet and r['state']!='1']
  print(p,wet,sum(r['marge']>0 for r in g),*[round(1000*min(r[k] for r in g),1) for k in ['marge','haut','bas']])
a=serie('cout72',96)
for v in '01':
 for wet in ('1000000','47000','10000','1000'):
  g=[r for r in a if r['version']==v and r['wet']==wet]
  assert len(g)==12
  keys=['repos','retour','entree','commande','lecture']
  print(v,wet,sum(all(r[k]>0 for k in keys) for r in g),*[round(min(r[k] for r in g)*1000,1) for k in keys])
