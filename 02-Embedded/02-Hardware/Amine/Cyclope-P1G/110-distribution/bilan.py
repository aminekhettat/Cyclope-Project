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
rows=list(csv.DictReader(open('plans.csv'),delimiter=';'))
for net in ('BAT','V33','VIO'):
 a=serie(net.lower()+'110',72)
 valeurs=[float(x['carres']) for x in rows if x['net']==net]
 for p in sorted({float(r['pic']) for r in a}):
  s=sel(a,pic=p)
  print(net,p,'A chute min et max mV',*[round(f(x['chute'] for x in s)*1000,3) for f in (min,max)],'perte max mW',round(max(x['diss'] for x in s)*1000,3))
 for r in a:
  n=valeurs[int(r['rev'])]
  estime=.01724*(n/float(r['hum'])/float(r['fac'])+2/(math.pi*.2*18))*(1+.00393*(float(r['tempcu'])-20))*float(r['pic'])
  assert abs(estime-r['chute'])<.00001
