"""Optimisation discrète de chaque diamètre et déplacement continu sous séparateurs locaux."""
from base import *
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix
import numpy as np
sys.path.insert(0,'../156-distribution')
from cuivre4 import sh,Point,LineString,poly
b=build()
vias=sorted((t for t in b.GetTracks() if isinstance(t,k.PCB_VIA)),key=lambda t:t.m_Uuid.AsString())
N=len(vias);assert N==318
coords=np.array([xy(v.GetPosition()) for v in vias]);nets=[v.GetNetname() for v in vias]
fixed=[]
for t in b.GetTracks():
 if not isinstance(t,k.PCB_VIA):fixed.append((t.GetNetname(),LineString([xy(t.GetStart()),xy(t.GetEnd())]),t.GetWidth()/2e6,'track'))
for f in b.GetFootprints():
 for pad in f.Pads():
  p=k.SHAPE_POLY_SET();pad.TransformShapeToPolygon(p,pad.GetLayer(),0,200,k.ERROR_OUTSIDE)
  for g in poly(p):fixed.append((pad.GetNetname(),g,0,'npth' if pad.GetAttribute()==k.PAD_ATTRIB_NPTH else 'pad'))
for d in b.GetDrawings():
 if d.GetLayer()==k.Edge_Cuts:fixed.append(('',LineString([xy(d.GetStart()),xy(d.GetEnd())]),0,'edge'))
tree=sh.STRtree([p[1] for p in fixed])
# Variables par via : dx dy |dx| |dy| progression 0,45 progression 0,50
cost=list(np.tile([0.,0.,1.,1.,-5.,-2.],N));upper=list(np.tile([.11,.11,.11,.11,1.,1.],N))
lower=list(np.tile([-.11,-.11,0.,0.,0.,0.],N));ints=list(np.tile([0,0,0,0,1,1],N))
values=[];cols=[];rows=[];limits=[]
def add(line,target):
 for j,c in line.items():
  values.append(c);cols.append(j);rows.append(len(limits))
 limits.append(target)
def slack(line,target,price):
 if target>0:
  line[len(cost)]=1;cost.append(price);lower.append(0);upper.append(target);ints.append(0)
 add(line,target)
for i,(v,c,n) in enumerate(zip(vias,coords,nets)):
 assert v.GetDrill()==200000 and v.GetWidth(0)==400000
 u=6*i;p=Point(c)
 if v.IsLocked():
  for j in range(6):lower[u+j]=upper[u+j]=0
 for a in range(2):
  for sign in (-1,1):add({u+a:sign,u+a+2:1},0)
 add({u+4:1,u+5:-1},0)
 add({u+2:-1,u+3:-1},-.14)
 for ix in tree.query(p.buffer(1.05)):
  net,g,w,kind=fixed[ix];D=p.distance(g)
  if net==n and kind=='track':
   if D<.20001+w:
    # Maintenir le recouvrement sur chaque branche, même si son axe est décentré.
    q=sh.get_point(sh.shortest_line(g,p),0);delta=np.array([q.x,q.y])-c
    for theta in np.arange(16)*np.pi/8:
     a,h=np.cos(theta),np.sin(theta)
     add({u:a,u+1:h,u+4:.024,u+5:.024},a*delta[0]+h*delta[1]-max(.145,D))
   continue
  if D<1e-8:raise ValueError((n,c,net))
  q=sh.get_point(sh.shortest_line(g,p),0)
  a,h=(c-np.array([q.x,q.y]))/D
  clearance=.501 if kind=='edge' else .252 if kind=='npth' else .05 if net==n else .151
  goal=w+.2+clearance-D
  add({u:a,u+1:h,u+4:-.025,u+5:-.025},min(goal,0))
  if kind=='npth':add({u:a,u+1:h},min(0,.551-D))
  if kind=='npth':slack({u:a,u+1:h},.602-D,150)
  if net!=n and kind=='track':slack({u:a,u+1:h},w+.355-D,200)
 for j in range(i):
  dist=np.linalg.norm(c-coords[j])
  if dist>1.1:continue
  z=j*6;a,h=(c-coords[j])/dist
  line={u:a,u+1:h,z:-a,z+1:-h}
  add({**line,u+4:-.025,u+5:-.025,z+4:-.025,z+5:-.025},min(0,(.551 if nets[j]!=n else .45)-dist))
  slack(line,(.701 if nets[j]!=n else .455)-dist,30)
A=coo_matrix((values,(rows,cols)),shape=(len(limits),len(cost))).tocsc()
print('Dimensions',A.shape,flush=True)
res=milp(cost,integrality=ints,bounds=Bounds(lower,upper),constraints=LinearConstraint(A,limits,np.inf),options=dict(time_limit=300,mip_rel_gap=.002,threads=1))
assert res.x is not None and np.min(A@res.x-np.array(limits))>=-1e-6
print(res.message,res.fun,res.mip_gap,flush=True)
out=[]
for i,(v,c,n) in enumerate(zip(vias,coords,nets)):
 r=res.x[6*i:6*i+6];d=400000+25000*round(sum(r[4:]))*2
 v.SetPosition(pt(*(c+r[:2])));v.SetWidth(d)
 out.append([v.m_Uuid.AsString(),n,*c,*xy(v.GetPosition()),d/1e6])
with open('Vias.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('UUID Net X0 Y0 X Y Diametre'.split());w.writerows(out)
from collections import Counter
print(Counter(r[-1] for r in out))
b.BuildConnectivity();save(b)
