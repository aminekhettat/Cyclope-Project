"""Contrôle du modèle linéaire par intégration exacte entre changements de pente."""
import re,math,csv,itertools
from pathlib import Path
log=Path('pwdnH137.log').read_text()
assert 'Total elapsed time:' in log and 'fail' not in log.lower()
steps=[tuple(map(float,r)) for r in re.findall(r'^\.step cs=(\S+) cx=(\S+) cl=(\S+) skew=(\S+)',log,re.M)]
assert len(steps)==24 and set(steps)==set(itertools.product([2e-13,1e-12,2e-12],[1e-13,5e-13],[5e-12,2e-11],[0,2e-8]))
data={}
for block in log.split('Measurement: ')[1:]:
 data[block.splitlines()[0]]={int(i):float(x) for i,x in re.findall(r'^ +([0-9]+)\s+(\S+)',block,re.M)}
assert set(data)=={'vmin','vmax','vclock'} and all(len(v)==24 for v in data.values())
rows=[]
for i,(cs,cx,cl,skew) in enumerate(steps,1):
 tau=1500*(cs+cx+cl)
 ramps=[(500+skew*1e9,510+skew*1e9,-3.3*cs)]
 for k in range(15):
  t=1000*k/24
  ramps.extend([(t,t+2,-3.3*cx),(t+500/24,t+500/24+2,3.3*cx)])
 v=2.8
 samples={}
 ts=sorted({400,490,600}|{x for a,b,q in ramps for x in (a,b) if x<=600})
 for a,b in zip(ts,ts[1:]):
  current=sum(q*1e9/(y-x) for x,y,q in ramps if x<=(a+b)/2<y)
  steady=2.8+1500*current
  v=steady+(v-steady)*math.exp(-(b-a)*1e-9/tau)
  samples[b]=v
 ref=[min(v for t,v in samples.items() if t>=490),max(v for t,v in samples.items() if t>=400),min(v for t,v in samples.items() if 400<=t<=490)]
 sim=[data[n][i] for n in ('vmin','vmax','vclock')]
 delta=max(abs(x-y) for x,y in zip(sim,ref))
 assert delta<.001,(i,ref,sim,delta)
 rows.append([i,cs*1e12,cx*1e12,cl*1e12,skew*1e9,*sim,delta*1000])
with open("Veille.csv","w") as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Cas','Csda_pF','Cclk_pF','Charge_pF','Decalage_ns','Minimum_V','Maximum_V','Min_horloge_seule_V','Ecart_max_mV'])
 for row in rows:w.writerow([round(x,6) for x in row])
print(min(rows,key=lambda r:r[5]),max(r[6] for r in rows),min(r[7] for r in rows),max(r[8] for r in rows),sum(r[5]<1.96 for r in rows))
