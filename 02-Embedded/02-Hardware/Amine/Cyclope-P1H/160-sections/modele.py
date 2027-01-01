"""Importer les matrices inchangées de H159 et affecter AL1 au modèle H157."""
from pathlib import Path
import sys
ref=Path('../159-passage')
sys.path.insert(0,'../158-retours')
import charges as c
from functools import lru_cache
src=Path('../158-retours')
@lru_cache(None)
def matrix(net,rev,fine):
 path=ref if net in ('GND','V33') else src
 num=159 if path==ref else (157 if net=='DOVDD' else 156)
 files=sorted(path.glob(f'{num}-{net}-*.csv'))
 assert len(files)==2
 vals=c.read(files[0 if fine else 1])
 return {r['Port']:{k['Port']:float(r[k['Port']])/1000 for k in vals} for r in vals}
c.matrix=matrix
rs=[]
for h in ('0.08','0.04','0.02'):
 row,=c.read(f'AL1-{h}.csv')
 assert row['Pas_mm']==h and row['Reseau']=='AL1' and float(row['Residu_A'])<1e-7
 rs.append(float(row['R_mOhm']))
 assert abs(rs[-1]-sum(float(row[k]) for k in ('F_mW','In1_mW','In2_mW','B_mW','Trous_mW')))<1e-5
assert max(rs)/min(rs)<1.01
c.new['AL1','io']=rs[-1]/1000
