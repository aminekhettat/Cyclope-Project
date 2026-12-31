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
a=serie('retour107',64)
b=serie('commande107',128)
def paires(rows):
 def ident(r):return tuple(r[k] for k in r if k!='rev' and type(r[k])==str)
 x,y=({ident(r):r for r in sel(rows,rev=rev)} for rev in (90,107))
 assert x.keys()==y.keys() and len(x)*2==len(rows)
 return [(x[k],y[k]) for k in x]
for key in ('peak','bounce'):
 pairs=paires(a)
 gains=[x[key]-y[key] for x,y in pairs]
 print(key,'réductions',sum(g>0 for g in gains),'sur 32, extrêmes V',min(gains),max(gains))
for rev in (90,107):
 for pol in (-1,1):
  r=sel(a,rev=rev,pol=pol)
  print(rev,pol,'pics V',*[max(x[k] for x in r) for k in ('peak','bounce')])
 for c in (20e-15,100e-15,300e-15,1e-12):
  r=sel(b,rev=rev,parasite=c)
  haut=min(x['mini'] for x in sel(r,charge=0));bas=max(x['maxi'] for x in sel(r,charge=1))
  print(rev,round(c*1e15),'fF minimum haut',round(haut,4),'maximum bas',round(bas,4),'pertes niveau logique',sum(x['mini']<1.4 if float(x['charge'])==0 else x['maxi']>.4 for x in r),'sur',len(r))
