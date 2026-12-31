from pathlib import Path
import csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
def read(name,n):
 base=name+'H71'
 log=Path(base+'.log').read_text().lower()
 assert 'total elapsed time' in log and not any(s in log for s in ('warning:', 'failed','error:', 'not found'))
 return lire(base,n)
from itertools import product
rows=read('alim',72)
seen=set()
for r in rows:
 v,R,I,C=[float(r[x]) for x in ('supply','rfeed','mem','ceff')]
 seen.add((v,R,I,C))
 assert abs(r['stable']-(v-(.35+I)*R))<.001
 assert abs(r['steady']-(r['stable']-14*I))<.0001
 assert abs(r['spi']-(r['low']-14*I))<.005
 r['rail_ok']=r['low']>=3 and r['high']<=3.6
 r['mem_270']=r['spi']>=2.7
 r['mem_300']=r['spi']>=3
assert seen==set(product((3.094,3.3,3.465),(.04,.16),(.01,.02,.03,.04),(4e-6,12e-6,22e-6)))
save('alimentation',rows)
for v in [3.094,3.3,3.465]:
 t=[a for a in rows if float(a['supply'])==v]
 print(v,min(x['low'] for x in t),max(x['high'] for x in t),min(x['spi'] for x in t),*[sum(x[k] for x in t) for k in ['rail_ok','mem_270','mem_300']])
