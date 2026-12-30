"""Calcul ohmique par différences finies sur pistes, pastilles et vias, zones remplies incluses."""
import sys,csv,math
from pathlib import Path
sys.path.insert(0,'../02-esd')
from cherche import k,xy,pt,trace,rect,nom,union_all
import numpy as np,scipy.sparse as sp,scipy.sparse.linalg as la
from shapely import contains_xy,Polygon
rho=1.724e-8
cas={'USB5':('J1','U2',1.307),'VBUS':('U2','U1',1.307),'BAT':('J3','U1',1.2),'VSYS':('U1','U3',1.2),'V33':('U3','U4',.858),'LX1':('U3','L1',2.713),'LX2':('U3','L1',2.713)}
def solve(b,name,pas):
 src,dst,current=cas[name]
 ps=[p for p in b.GetPads() if p.GetNetname()==name]
 ts=[i for i in b.GetTracks() if i.GetNetname()==name]
 vs=[i for i in ts if isinstance(i,k.PCB_VIA)]
 tr=[i for i in ts if not isinstance(i,k.PCB_VIA)]
 assert not any(i.GetLayer()==k.In1_Cu for i in tr)
 # 0 et 1 sont les deux électrodes. Les nœuds suivants sont réservés aux fûts.
 edges=[];N=2+3*len(vs)
 for j,(layer,ep) in enumerate([(k.F_Cu,35),(k.In2_Cu,17.5),(k.B_Cu,35)]):
  pads=[p for p in ps if p.IsOnLayer(layer)]
  parts=[trace(i) for i in tr if i.GetLayer()==layer]+[rect(p) for p in pads]+[pt(i).buffer(.2) for i in vs]
  for zone in b.Zones():
   if zone.GetNetname()!=name or zone.GetLayer()!=layer:continue
   fill=zone.GetFilledPolysList(layer)
   for jz in range(fill.OutlineCount()):
    contour=fill.Outline(jz)
    assert fill.HoleCount(jz)==0
    shape=Polygon([xy(contour.CPoint(t)) for t in range(contour.PointCount())]).buffer(0)
    assert abs(shape.area-abs(contour.Area())/1e12)<1e-4
    parts.append(shape)
  if not parts:continue
  geom=union_all(parts)
  for island in ([geom] if geom.geom_type=='Polygon' else geom.geoms):
   x0,y0,x1,y1=island.bounds
   X,Y=np.meshgrid(np.arange(x0-pas,x1+2*pas,pas),np.arange(y0-pas,y1+2*pas,pas))
   mask=contains_xy(island,X,Y)
   ix=np.full(X.shape,-1,dtype=int)
   for i,v in enumerate(vs):
    if not island.contains(pt(v)):continue
    ix[mask&contains_xy(pt(v).buffer(.1),X,Y)]=2+i*3+j
   for p in pads:
    if nom(p) not in [src,dst] or not island.covers(pt(p)):continue
    contact=mask&contains_xy(pt(p).buffer(.08),X,Y)
    assert contact.any() and ((ix[contact]<0)|(ix[contact]==int(nom(p)==dst))).all(),(name,nom(p))
    ix[contact]=int(nom(p)==dst)
   if (ix>=0).sum()==0:continue
   cells=mask&(ix<0);n=cells.sum()
   ix[cells]=np.arange(N,N+n);N+=n
   for axis in (0,1):
    m=np.roll(ix,1,axis);ok=(ix>=0)&(m>=0)&(ix!=m)
    edges.append((ix[ok],m[ok],np.full(ok.sum(),ep*1e-6/rho)))
 for i in range(len(vs)):
  for j,mm in enumerate([.9,.1]):
   a=2+i*3+j;edges.append(([a],[a+1],[math.pi*.0002*.00002/(rho*mm*.001)]))
 a,c,g=[np.concatenate(col) for col in zip(*edges)]
 links=sp.coo_matrix((g,(a,c)),shape=(N,N)).tocsr()
 graph=links+links.T
 labels=sp.csgraph.connected_components(graph,directed=False)[1]
 if labels[0]!=labels[1]:return None
 lap=sp.csgraph.laplacian(graph).tocsr()
 free=np.flatnonzero(labels==labels[0])[2:]
 v=np.zeros(N);v[0]=1
 v[free]=la.spsolve(lap[free,:][:,free],-(lap@v)[free])
 q=lap@v
 assert abs(q[0]+q[1])<1e-6 and q[0]>0
 return round(1000/q[0],5)
with open('chutes.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('carte net I_A mOhm_40um mOhm_25um mV_20C mW_20C'.split())
 for label,file in [('P1E','../../Cyclope-P1E/Dossier'),('P1G-C','routage'),('BAT6','bat6'),('BAT12','bat12')]:
  board=k.LoadBoard(str(Path(file,'P1A.kicad_pcb').resolve()))
  for net,(_,_,i) in cas.items():
   r1,r2=[solve(board,net,d) for d in (.04,.025)]
   w.writerow([label,net,i,r1,r2,round(i*r2,3) if r2 else '',round(i*i*r2,3) if r2 else ''])
   f.flush()
