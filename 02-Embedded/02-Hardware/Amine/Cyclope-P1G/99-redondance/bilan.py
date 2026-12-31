import csv,sys,math
from pathlib import Path
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n+'99',N)
 log=Path(n+'99.log').read_text()
 assert 'Total elapsed time:' in log and 'failed' not in log.lower() and 'not found' not in log.lower()
 assert all(len(x)==len(a[0]) and all(math.isfinite(float(y)) for k,y in x.items() if k!='banc') for x in a)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
def sel(a,**keys):
 b=[x for x in a if all(float(x[k])==v for k,v in keys.items())]
 assert b
 return b
for nom,count in [('serie',2),('double',4)]:
 a=serie(nom,24*(1+2*count))
 for p in [0]+[j+i for j in (1,5) for i in range(count)]:
  b=sel(a,panne=p)
  off=sel(b,pont=1e9)
  fuite=[r for r in sel(b,pont=100) if r['abus']<.5]
  cc=[r for r in sel(b,pont=.05) if r['abus']<.5]
  print(nom,p,'arrêts sans défaut (départ puis fin)',*[sum(x[k]>.5 for x in off) for k in ('abus','fin')],'/8, détections 100 Ω à 5/6 ms puis USB',*[sum(x[k]>.5 for x in fuite) for k in ('trip','tard','usb')],'/',len(fuite),'CC à 5 ms',sum(x['trip']>.5 for x in cc),'/',len(cc),'max µJ 100 Ω',round(max(x['energie'] for x in fuite)*1e6,1))
 actifs=[x for x in a if x['abus']<.5]
 assert min(x['avant'] for x in actifs)>3.11
 coupes=[x for x in actifs if float(x['pont'])<=100]
 assert all(x['fin']>.5 and x['tension']<.1 for x in coupes)
 print(nom,len(coupes),'coupures maintenues, dont',sum(float(x['bouton'])==1 for x in coupes),'avec charge bouton')
