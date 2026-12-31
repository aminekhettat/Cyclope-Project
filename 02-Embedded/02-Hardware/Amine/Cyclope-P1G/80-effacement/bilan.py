import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'80',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
a=serie('arret',144)
for i in range(16):
 g=[r for r in a if int(r['scenario'])==i]
 print(i,sum(r["apres"]<.4 for r in g),sum(r['debut']>.4 for r in g),sum(r['marche']>1.2 for r in g),sum(r['fin']<.4 for r in g),sum(r['mini']>1.2 for r in g),*[round(f(r['duree'] for r in g),4) for f in (min,max)])
b=serie('priorite',144)
for f in sorted(set(r['film'] for r in b),key=float,reverse=True):
 for c in ('0','1'):
  g=[r for r in b if r['cible']==c and r['film']==f]
  def ok(r):
   v=float(r['rail'])
   return min(r['repos'],r['retour'])>.75*v and r['demande_v']<.15*v and r['efface']>11e-9 and r['courant']<=(.0012 if r['demande']=='2' else .001)
  print(f,c,sum(map(ok,g)),*[round(min(x for x in l),5) for l in [[min(r['repos'],r['retour'])-.75*float(r['rail']) for r in g],[.15*float(r['rail'])-r['demande_v'] for r in g],[r['efface']*1e6 for r in g]]])
b=serie('pont',30)
for f in sorted(set(r['pont'] for r in b),key=float,reverse=True):
 g=[r for r in b if r['pont']==f]
 print('pont',f,sum(r['marche']>1.2 for r in g),sum(r['apres']<.4 for r in g),sum(r['apres']<.4 and r['scenario']=='4' for r in g))
for i in [5,6,7,8]:
 g=[r for r in a if int(r['scenario'])==i]
 assert len(g)==9 and all(r['marche']>1.2 and r['apres']<.4 for r in g)
assert all(r['duree']==0 for r in a if r['scenario'] in ('0','13'))
