import csv,sys,math
from pathlib import Path
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n ,N)
 log=Path(n+'.log').read_text()
 assert 'Total elapsed time:' in log and 'failed' not in log.lower() and 'not found' not in log.lower()
 assert all(len(x)==len(a[0]) and all(math.isfinite(float(y)) for k,y in x.items() if k!='banc') for x in a)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
def sel(a,**keys):
 b=[x for x in a if all(float(x[k])==v for k,v in keys.items())]
 assert b
 return b
a=serie('retour101',80)
for p in (0,1):
 for g in range(5):
  b=sel(a,geste=g,persiste=p)
  assert len(b)==8
  print('défaut persistant',p,'geste',g,'sur 8, RUN avant',sum(x['debut']>.5 for x in b),'pendant',sum(x['creux']>.5 for x in b),'retour',sum(x['retour']>.5 for x in b),'EN max V',round(max(x['pointe'] for x in b),6),'V33 actif',sum(x['reveil']>1 for x in b),'RUN fin',sum(x['fin']>.5 for x in b),'EN fin min V',round(min(x['sortie'] for x in b),4))
for x in a:
 avant=float(x['geste'])==2
 apres=float(x['geste'])==4 and not float(x['persiste'])
 assert (x['debut']>.5)==avant and (x['actif']>1.2)==avant
 assert x['creux']<.5 and x['retour']<.5 and x['pointe']<.4 and x['reveil']<1
 assert (x['fin']>.5)==apres and (x['sortie']>1.2)==apres
