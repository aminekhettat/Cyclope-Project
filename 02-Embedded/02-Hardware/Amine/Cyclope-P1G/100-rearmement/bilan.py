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
a=serie('service100',128)
assert all(x['avant']>3.11 and x['bloque']>.5 for x in a)
for mode in range(4):
 for p in (0,1):
  b=sel(a,mode=mode,persiste=p)
  assert len(b)==16
  print('mode',mode,'défaut persistant',p,'sur 16, RAZ bas puis haut',sum(x['seuil']<.4 and x['retour']>2.7 for x in b),'ON > 350 mV sous garde',sum(x['garde']>.35 for x in b),'SYS_V > 1 V sous garde',sum(x['relance']>1 for x in b),'verrouillés à 84 ms',sum(x['fin']>.5 for x in b),'alimentés >3 V',sum(x['tension']>3 for x in b),'max µJ après garde',round(max(x['energie'] for x in b)*1e6,2))
nom=sel(a,mode=0)
assert all(x['garde']<.35 and x['relance']<.1 and x['seuil']<.4 and x['retour']>2.7 for x in nom)
assert all(x['fin']<.5 and x['tension']>3 for x in sel(nom,persiste=0))
assert all(x['fin']>.5 and x['tension']<.1 for x in sel(nom,persiste=1))
print('Mode 0, extrema V, ON max',max(x['garde'] for x in nom),'RAZ max bas',max(x['seuil'] for x in nom),'RAZ min haut',min(x['retour'] for x in nom))
