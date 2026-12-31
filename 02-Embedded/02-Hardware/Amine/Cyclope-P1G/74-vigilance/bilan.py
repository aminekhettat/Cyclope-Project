import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n,N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
a=serie('traces74',90)
for i in range(10):
 g=[r for r in a if int(r['scenario'])==i]
 assert len(g)==9
 print(i,sum(r['debut']>.4 for r in g),sum(r['marche']>1.2 for r in g),sum(r['fin']<.4 for r in g),sum(r['mini']>1.2 for r in g),*[round(f(r['duree'] for r in g),4) for f in (min,max)])
 assert all(r['debut']<.4 and r['marche']>1.2 and (r['mini']>1.2 if i in (0,1,6,7) else r['fin']<.4) for r in g)
b=serie('led74',72)
for wet in ('1000000','10000','1000'):
 g=[r for r in b if r['wet']==wet]
 assert len(g)==24
 ms=[min(r['haut']-.7*float(r['rail']),.3*float(r['rail'])-max(r['bas'],r['fin'])) for r in g]
 print(wet,sum(m>0 for m in ms),round(min(ms),4),round(1000*max(r['debit'] for r in g),3),round(1000*max(r['diode'] for r in g),3))
