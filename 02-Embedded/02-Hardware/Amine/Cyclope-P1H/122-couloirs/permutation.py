"""Permuter uniquement des emplacements de même empreinte. Pondérer le découplage local."""
import math,csv
from scipy.optimize import linear_sum_assignment
from collections import defaultdict
def arranger(b,rows):
 group=defaultdict(list);anchors=defaultdict(list);wires=defaultdict(list)
 fixed={'C8','C601','C301','C17','C18','C19','C151','C152','C153','C154','C155','C156','C481','C482','C161','R32','R95','C109','C110','C91','C92','C93','C94','C95','C96','R19','R20','R1','R2','C1','C7','C25','C26','C27','C28','C37','R10','R9','R3','R4','R16','R17','R18','C36','C12'}
 clusters={'U95':'C91 C92','U96':'C93 C94','U97':'C95 C96','U161':'C161 R32 R95','U151':'C151 C152 C481','U152':'C153 C154 C482','U153':'C155 C156','U109':'C109','U110':'C110','U301':'C301','U601':'C601','J2':'C17 C18 C19 R24 R25 R38 R39','U4':'R26 R35 R36 R37','U1':'R12 R13'}
 owner={r:u for u,v in clusters.items() for r in v.split()}
 def xyz(v):return tuple(map(float,v[:3]))
 def dist(a,d):return math.hypot(a[1]-d[1],a[2]-d[2])+2.4*(a[0]!=d[0])
 for r in rows:
  f=b.FindFootprintByReference(r);fp=str(f.GetFPID().GetLibItemName())
  mobile=('0402' in fp or r.startswith('TP')) and r not in fixed
  if mobile:group[fp].append(r)
  for p in f.Pads():
   n=p.GetNetname()
   if n in ('','GND','V33') or n.startswith('unconnected-'):continue
   wires[r].append(n)
   if not mobile:
    pos=p.GetPosition();a=xyz(rows[r])
    anchors[n].append((r,(a[0],a[1]+(pos.x-f.GetPosition().x)/1e6,a[2]-(pos.y-f.GetPosition().y)/1e6)))
 def cost(r,s):
  loc=xyz(rows[s]);total=.045*dist(xyz(rows[r]),loc)
  if r in owner:
   u=owner[r];points=[p for n in wires[r] for j,p in anchors[n] if j==u]
   total+=(5 if r.startswith('C') or r=='R32' else 1.5)*min(dist(loc,p) for p in points or [xyz(rows[u])])
  for n in wires[r]:
   if anchors[n]:total+=min(dist(loc,p) for j,p in anchors[n])*(2 if n in ('MCLK','DRV') else 1)
  if r.startswith('TP') and r not in ('TP5','TP6') and loc[0]==0:total+=1.2
  return total
 report=[['Repère','Emplacement H121','Coût avant','Coût après']]
 for fp,g in group.items():
  values=[[cost(r,s) for s in g] for r in g]
  _,index=linear_sum_assignment(values)
  moves={}
  for i,j in enumerate(index):
   moves[g[i]]=rows[g[j]]
   report.append([g[i],g[j],round(values[i][i],3),round(values[i][j],3)])
  rows.update(moves)
 with open('Permutation.csv','w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(report)
