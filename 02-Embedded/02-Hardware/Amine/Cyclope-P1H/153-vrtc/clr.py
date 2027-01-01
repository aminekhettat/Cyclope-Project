"""Comparer le banc LTspice au modèle RC à rampe linéaire de CLR2_N."""
import math,csv,itertools,re
from pathlib import Path
lines=Path('clrH142.log').read_text()
assert 'Total elapsed time:' in lines and 'fail' not in lines.lower()
steps=[tuple(map(float,s)) for s in re.findall(r'\.step cm=(\S+) cl=(\S+) tf=(\S+)',lines)]
assert len(steps)==24 and set(steps)==set(itertools.product([1e-13,5e-13,1e-12,2e-12],[5e-12,1e-11,2e-11],[5e-10,5e-9]))
meas={}
for part in lines.split('Measurement: ')[1:]:
 meas[part.splitlines()[0].strip()]={int(i):float(x) for i,x in re.findall(r'^ +([0-9]+)\s+(\S+)',part,re.M)}
assert set(meas)=={'minimum','late'}
assert any(r[1:3]==['R11','100k'] for r in csv.reader(open('BOM.csv'),delimiter=';'))
with open('TransitoiresMR.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow(['Couplage_pF','Charge_pF','Front_ns','Minimum_V','A_1us_V','Erreur_max_mV'])
 for i,(cm,cl,tf) in enumerate(steps,1):
  tau=100000*(cm+cl)
  delta=3.3*cm/(cm+cl)*(-math.expm1(-tf/tau))*tau/tf
  v=meas['minimum'][i];u=meas['late'][i]
  err=max(abs(v-(3.3-delta)),abs(u-(3.3-delta*math.exp(-(1e-6-2e-9-tf)/tau))))
  assert err<0.001,(i,err)
  w.writerow([round(cm*1e12,2),round(cl*1e12,2),round(tf*1e9,2),round(v,6),round(u,6),round(err*1000,6)])
