from pathlib import Path
import sys,csv
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
schmitt='--schmitt' in sys.argv
base='schmitt' if schmitt else 'repli'
key='option' if schmitt else 'topo'
s=Path(base+'H59.log').read_text().lower()
assert 'total elapsed time' in s and not any(x in s for x in ('warning:', 'failed','error:'))
rows=lire(base+'H59',64 if schmitt else 96)
for r in rows:
 v=2.884 if int(r['corner'])%2 else 2.716
 lo,hi=.2*v,.8*v
 assert r['r0']>=hi and r['p0']<=lo and r['c0']>=hi
 r['front_ns_V']=round((r['t08']-r['t20'])*1e9/1.2,3)
 r['reset']=int(r['rmax']<=lo)
 r['horloge']=int(r['cmax']<=lo)
 r['veille']=int(r['pmin']>=hi)
 r['ensemble']=r['reset']*r['horloge']*r['veille']
 r['a_1us']=int(r['v1']<=lo and r['v2']>=hi and r['v3']<=lo)
 r['front']=int(r['front_ns_V']<=10)
save(base,rows)
stats=[]
for t in range(2 if schmitt else 3):
 for f in range(4):
  subset=[x for x in rows if int(x[key])==t and int(x['fault'])==f]
  assert len(subset)==8
  line={key:t,'defaut':f}
  for k in ('reset','horloge','veille','ensemble','a_1us','front'):
   line[k]=sum(x[k] for x in subset)
  line['max_ns_V']=max(x['front_ns_V'] for x in subset)
  stats.append(line)
save('bilan-'+base,stats)
