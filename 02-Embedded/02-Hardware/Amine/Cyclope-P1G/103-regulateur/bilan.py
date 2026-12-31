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
for n in sys.argv[1:] or ['commun','separe']:
 a=serie(n+'103',288)
 assert 'tolerance relaxed' not in Path(n+'103.log').read_text().lower()
 print(n)
 for p in (0,1,5):
  s=sel(a,panne=p)
  ok=sel(s,pont=1e9)
  cas=[x for x in sel(s,pont=100) if x['abus']<.5]
  print('panne',p,'sur 48, refus puis arrêts',*[sum(x[k]>.5 for x in ok) for k in ('abus','fin')],'détections 100 Ω à 5 puis 5,99 ms',*[sum(x[k]>.5 for x in cas) for k in ('trip','tard')],'sur',len(cas))
  for t in (250e-6,550e-6,.001):
   b=sel(ok,soft=t)
   print(round(t*1e6),'µs, refus',sum(x['abus']>.5 for x in b),'sur',len(b),'pic mA',round(1000*max(x['pointe'] for x in b),2),'diff mV',round(1000*max(x['diff'] for x in b),2))
  assert all(x['fin']>.5 for x in cas)
 print('AON min en régime V',min(x['regule'] for x in a if x['abus']<.5),'AON max en défaut à 55 ms V',max(x['residu'] for x in sel(a,pont=100)))
if not sys.argv[1:]:
 a=serie('purge103',32)
 assert all(x['abus']<.5 and x['fin']>.5 for x in a)
 for p in (0,1):
  b=sel(a,decharge=p)
  print('décharge',p,'min puis max ms entre mémoire et AON <400 mV',*[fn(x['fin_aon'] for x in b)*1e3 for fn in (min,max)],'résidu max à 55 ms V',max(x['residu'] for x in b))
 def pairs(n):
  with open(n+'103.csv') as f:
   return {tuple(float(r[i]) for i in ('alim','pont','coin','bouton','panne','soft','cap')):r for r in csv.DictReader(f,delimiter=';')}
 c,d=pairs('commun'),pairs('separe')
 assert len(c)==len(d)==288 and c.keys()==d.keys()
 print('Plus grand écart sur le pic différentiel intact, µV',max(abs(float(c[i]['diff'])-float(d[i]['diff'])) for i in c if i[4]==0)*1e6)
 print('Plus grand courant statique bouton maintenu, mA',max(float(x['statique']) for i,x in c.items() if i[3]==1)*1e3)
