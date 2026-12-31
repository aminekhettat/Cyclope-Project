import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'78',N)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
a=serie('retours',112)
for i in range(7):
 g=[r for r in a if int(r['defaut'])==i]
 def ok(r):
  v=float(r['sys'])
  return r['mini']>=2.7 and r['repos']>.7*v and r['actif']<.3*v and r['retour']>.7*v
 def pb(r):return r['bouton']<=.84 if int(r['appui']) else r['bouton']>=1.96
 print(i,len(g),sum(map(ok,g)),sum(map(pb,g)),*[round(op(r[k] for r in g),5) for k,op in [('mini',min),('masse',max),('actif',max),('bouton',min)]])
