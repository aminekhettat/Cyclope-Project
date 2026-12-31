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
a=serie('milieu102',216)
for p in range(9):
 b=sel(a,panne=p)
 ok=sel(b,pont=1e9)
 print('panne',p,'départs refusés sur 8',sum(x['abus']>.5 for x in ok),'arrêts à 55 ms',sum(x['fin']>.5 for x in ok),'pic départ mV',round(1000*max(x['diff'] for x in ok),2))
 for r in (.05,100):
  cas=[x for x in sel(b,pont=r) if x['abus']<.5]
  print(r,'Ω coupé à 5 puis 5,99 ms',*[sum(x[k]>.5 for x in cas) for k in ('trip','tard')],'sur',len(cas),'max µJ',round(1e6*max(x['energie'] for x in cas),1))
assert all(x['abus']<.5 and x['avant']>3.11 for x in a)
assert all((x['fin']>.5)==(float(x['pont'])<1e8) for x in a)
b=serie('coins102',384)
for p in (0,1,5):
 s=sel(b,panne=p)
 ok=sel(s,pont=1e9)
 cas=[x for x in sel(s,pont=100) if x['abus']<.5]
 print('coins',p,'refus à 23 puis 55 ms sur',len(ok),*[sum(x[k]>.5 for x in ok) for k in ('abus','fin')],'détections 100 Ω à 5 et 5,99 ms',*[sum(x[k]>.5 for x in cas) for k in ('trip','tard')],'sur',len(cas))
b=serie('initial102',96)
for r in (.05,100):
 s=sel(b,pont=r)
 print('initial',r,'coupés à 23 et 55 ms',*[sum(x[k]>.5 for x in s) for k in ('coupe','fin')],'sur',len(s),'max ms depuis ON=350 mV',max(x['delai_def'] for x in s)*1e3,'max V',max(x['maxi'] for x in s),'max µJ',max(x['energie'] for x in s)*1e6)
b=serie('fort102',48)
for r in (.05,1,4.7):
 s=sel(b,pont=r)
 print('fort',r,'coupés à 1 ms',sum(x['rapide']>.5 for x in s),'sur',len(s),'pic A',max(x['pic'] for x in s),'après 4 µs A',max(x['apres'] for x in s),'shunt max µJ',max(x['chauffe'] for x in s)*1e6)
if Path('temps.csv').exists():
 rows=list(csv.DictReader(open('temps.csv'),delimiter=';'))
 for n in ('milieu','initial','fort','coins'):
  group=[x for x in rows if x['banc']==n]
  src=list(csv.DictReader(open(n+'102.csv'),delimiter=';'))
  assert [int(r['cas']) for r in group]==[i for i,x in enumerate(src,1) if float(x['pont'])<1e8 and float(x.get('abus',0))<.5]
  print(n,len(group),'max µs alerte puis <100 mV et pic R1 en W',*[max(float(x[k]) for x in group) for k in ('memoire_us','hors_tension_us','pic_R1_W')])
