"""Franchissements interpolés aux deux ports V33. Le port de U81 reste inconnu."""
import csv,hashlib
from pathlib import Path
import numpy as np
net=Path('../250-temoin-u3/Direct.cir').read_bytes()
sha=hashlib.sha256(net).hexdigest()
raw=[]
for p in sorted(Path('../254-bobine').glob('Trace-*.csv')):
 with open(p) as f:d=list(csv.DictReader(f,delimiter=';'))
 assert d[0]['SHA256_initial']==sha
 m=np.array([[float(r[k]) for k in ('us','V(out)','V(radio)','V(pg)')] for r in d])
 if raw:
  assert np.array_equal(m[:2],raw[-2:])
  m=m[2:]
 raw.extend(m)
 stop=int(p.stem.split('-')[-1])
a=np.array(raw)
t=a[:,0]
assert (np.diff(t)>0).all() and stop>=410
rows=[]
for j,where in enumerate(['U3','WROOM','PG_modele'],1):
 s=a[:,j]
 z=np.r_[300,t[(t>300)&(t<stop)],stop]
 v=np.interp(z,t,s)
 for target in ([2.] if j==3 else [3.,3.15,3.3,3.6]):
  def at(k):return z[k]+(target-v[k])*(z[k+1]-z[k])/(v[k+1]-v[k])
  up=at(np.flatnonzero((v[:-1]<=target)&(v[1:]>target)))
  dn=at(np.flatnonzero((v[:-1]>target)&(v[1:]<=target)))
  assert v[0]<target and len(up)-len(dn)==int(v[-1]>target)
  rows.append([where,stop,target,len(up),len(dn),up[0] if len(up) else '',dn[-1] if len(dn) else '',v.max(),v[-1],target-v.max()])
with open('Montee.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Port Fin_us Seuil_V Hausses Baisses Premier_haut_us Dernier_bas_us Maximum_V Dernier_V Seuil_moins_max_V'.split());w.writerows(rows)
