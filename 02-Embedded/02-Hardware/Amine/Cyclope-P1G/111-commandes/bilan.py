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
a=serie('stop111',384)
for rd in (50,200):
 r=sel(a,fault=0,rd=rd)
 print('STOP sans défaut injecté, pilote',rd,'Ω',sum(x['active']<=.3*float(x['sys']) for x in r),'sur',len(r),'grille min V',round(min(x['haut'] for x in r),4))
for f in range(6):
 r=sel(a,fault=f,rd=50)
 print('Défaut',f,'sur',len(r),'repos, commande, libération, insertion réussis',*[sum(x[k]*s>=t*(4.4 if k=='plug' else float(x['sys'])) for x in r) for k,s,t in [('idle',1,.7),('active',-1,-.3),('release',1,.7),('plug',1,.7)]])
a=serie('pistes111',128)
print('Chute maximale à 5 mA en mV',max(x['chute'] for x in a)*1e3,'capacité maximale pF',max(x['capa'] for x in a))
a=serie('rail111',72)
print('V33 à 600 mA, mV',*[f(x['chute'] for x in sel(a,pic=.6))*1000 for f in (min,max)])
