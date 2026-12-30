"""Permutation de sites de même empreinte, sans déplacement des circuits."""
from base import *
from scipy.optimize import linear_sum_assignment
import numpy as np,sys
from collections import defaultdict
b=k.LoadBoard('KiCad/Principal.kicad_pcb')
rows={x['repère']:x for x in read('brut.csv')}
obj={f.GetReference():f for f in b.GetFootprints()}
def pad(r,n):
 return xy(obj[r].FindPadByNumber(str(n)).GetPosition())
def xyz(r,n):
 return (*pad(r,n),int(rows[r]['dos']))
def dist(x,y):
 return math.hypot(x[0]-y[0],x[1]-y[1])+2.0*(x[2]!=y[2])
def net(r,n):return obj[r].FindPadByNumber(str(n)).GetNetname().split('/')[-1]
fixed=defaultdict(list)
for r,f in obj.items():
 if r[0] in 'RC' or r.startswith('TP'):continue
 for p in f.Pads():
  if p.GetNumber():fixed[p.GetNetname().split('/')[-1]].append(xyz(r,p.GetNumber()))
# La broche visée prime sur une simple proximité du centre du boîtier.
cibles={'C301':'U301.24','C302':'U301.23','C303':'U302.24','C304':'U302.23','C305':'U303.3','C306':'U303.7','C401':'U401.16','C201':'U201.1','C202':'U201.6','C203':'U202.1','C204':'U202.5','C205':'U203.1','C206':'U203.5','C21':'U4.2','C22':'U4.2','C12':'U4.3','C104':'U102.3','C106':'U103.8','C105':'Q101.1','C209':'U201.3','C210':'U202.3','C211':'U203.3','C37':'U2.7','C41':'U3.1','R41':'U3.1'}
for r,t in cibles.items():assert net(r,1)==net(*t.split('.')),(r,t)
def cost(r,points):
 if r in cibles:return 3*dist(points[0],xyz(*cibles[r].split('.')))
 if r.startswith('TP'):return min(dist(points[0],t) for t in fixed[net(r,1)])
 default='U103' if r in ['R113','R114','R115','R116','R122'] else 'U101'
 total=0
 for n,q in enumerate(points,1):
  name=net(r,n)
  if name in ['V33','SYS','GND','VIO','BAT','VBUS','USB5']:continue
  total+=min(dist(q,t) for t in fixed[name] or [xyz(default,1)])
 return total
frozen='C301 C302 C303 C304 R19 R20 R9 R10 R23 R40 C5 C6 C7 C8 C9 C10 C11 C21 C36 C40 C101 C102 C103'.split()
groups=defaultdict(list)
for r in rows:
 if (r[0] in 'RC' or r.startswith('TP')) and r not in frozen:groups[obj[r].GetFPIDAsString()].append(r)
result=[];new=rows.copy()
for group in groups.values():
 points={r:[xyz(r,i) for i in range(1,2 if r.startswith('TP') else 3)] for r in group}
 costs=np.array([[[cost(r,points[j]),cost(r,points[j][::-1])] for j in group] for r in group])
 for a,z in zip(*linear_sum_assignment(np.min(costs,axis=2))):
  r=group[a];j=group[z];flip=int(costs[a,z].argmin())
  new[r]=dict(rows[j],repère=r,angle=(int(rows[j]['angle'])+flip*180+180)%360-180)
  result.append(dict(repère=r,site=j,cible=cibles.get(r,''),avant=round(costs[a,a,0],4),apres=round(costs[a,z,flip],4)))
print(sum(x['avant'] for x in result),sum(x['apres'] for x in result))
save('permutations.csv',result);save('placement.csv',list(new.values()))
