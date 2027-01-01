"""Comparer le banc LTspice au modèle RC à deux nœuds et rampe linéaire de USB_DM vers ARM38."""
import math,csv,itertools,re
from pathlib import Path
lines=Path('armH144.log').read_text()
assert 'Total elapsed time:' in lines and 'fail' not in lines.lower()
steps=[tuple(map(float,s)) for s in re.findall(r'\.step cm=(\S+) cl=(\S+) tf=(\S+)',lines)]
assert len(steps)==24 and set(steps)==set(itertools.product([1e-13,5e-13,1e-12,2e-12],[5e-12,1e-11,2e-11],[5e-10,5e-9]))
meas={}
for part in lines.split('Measurement: ')[1:]:
 meas[part.splitlines()[0].strip()]={int(i):float(x) for i,x in re.findall(r'^ +([0-9]+)\s+(\S+)',part,re.M)}
assert set(meas)=={'peak','late','rcmax'}
import numpy as np
from scipy.linalg import expm
with open('Branche.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Couplage_pF','Charge_pF','Front_ns','Pic_V','A_85ns_V','Pic_RC_sur_200ns_mV','Erreur_max_mV'])
 for i,(cm,cl,tf) in enumerate(steps,1):
  # Solution de C dV/dt + G V = I pendant le front puis en régime libre.
  C=np.diag([cl+cm,4.7e-9])
  G=np.array([[1/4700+1/47000,-1/47000],[-1/47000,1/47000]])
  A=-np.linalg.solve(C,G)
  end=(np.eye(2)-expm(A*tf))@np.linalg.solve(G,[cm*3.3/tf,0])
  late=expm(A*(83e-9-tf))@end
  v,u,r=[meas[m][i] for m in ['peak','late','rcmax']]
  err=max(abs(v-end[0]),abs(u-late[0]))
  assert err<1e-5 and 0<r<.002,(i,err,r)
  w.writerow([round(cm*1e12,2),round(cl*1e12,2),round(tf*1e9,2),round(v,6),round(u,6),round(r*1000,6),round(err*1000,6)])
