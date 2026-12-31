from pathlib import Path
import csv,sys,itertools
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
n='mf55H35'
log=Path(n+'.log').read_text()
assert 'Total elapsed time' in log and not any(x in log.lower() for x in ('warning','error:','failed'))
rows=lire(n,96)
assert {tuple(int(r[k]) for k in ('corner','pathcase','age')) for r in rows}==set(itertools.product(range(8),range(4),range(3)))
for r in rows:
 c,p,a=[int(r[k]) for k in ('corner','pathcase','age')]
 offset=(0,.32,-1.2,.8)[p]*.035
 ntc=(9900,10100)[c%2]*(1+.03*(a-1))+.035
 top=(9900,10100)[c%4//2]
 assert abs(r['check']-(offset+(4.4-offset)*ntc/(ntc+top)))<.001
 assert r['cold']<r['warm']<r['hot']
with open('mf55.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for p in range(4):
 for mode in ['initial','derive']:
  x=[r for r in rows if int(r['pathcase'])==p and (mode=='derive' or int(r['age'])==1)]
  print(p,mode,len(x),*[f"{min(r[k] for r in x):.3f}..{max(r[k] for r in x):.3f}" for k in ['cold','warm','hot']],sum(0<=r['cold'] and r['hot']<=45 for r in x))
