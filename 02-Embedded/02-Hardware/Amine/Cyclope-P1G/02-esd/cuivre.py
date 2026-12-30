"""Résistance de feuille, face B locale, vers les vias GND supposés équipotentiels."""
from pathlib import Path
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as la,scipy.ndimage as ndi
from shapely import contains_xy, union_all
from cherche import k,xy,pt,trace,rect,nom
import csv
def mesure(carte,pas):
 b=k.LoadBoard(str(Path(carte,'P1A.kicad_pcb').resolve()))
 gd=[p for p in b.GetPads() if p.GetNetname()=='GND' and p.IsOnLayer(k.B_Cu)]
 pistes=[i for i in b.GetTracks() if i.GetNetname()=='GND']
 vias=[pt(i) for i in pistes if isinstance(i,k.PCB_VIA)]
 vias.extend(pt(p) for p in gd if p.GetDrillSize().x>0)
 cu=union_all([trace(i) for i in pistes if not isinstance(i,k.PCB_VIA) and i.GetLayer()==k.B_Cu]+[rect(p) for p in gd]+[v.buffer(.2) for v in vias])
 ret=union_all([v.buffer(.1) for v in vias])
 for p in sorted([p for p in gd if nom(p) in ['D'+str(j) for j in range(1,9)]],key=nom):
  x,y=xy(p.GetPosition())
  # Les limites englobent toute l'île connexe ou le calcul est refusé.
  geom=next(g for g in cu.geoms if g.covers(pt(p)))
  x0,y0,x1,y1=geom.bounds
  X,Y=np.meshgrid(np.arange(x0-pas,x1+2*pas,pas),np.arange(y0-pas,y1+2*pas,pas))
  mask=contains_xy(geom,X,Y);sink=contains_xy(ret,X,Y)&mask
  src=mask&(((X-x)**2+(Y-y)**2)<.09**2)
  assert sink.any() and src.any()
  if (src&sink).any():yield nom(p),0;continue
  # Injection équipotentielle de 1 V. Les frontières extérieures sont isolantes.
  src=src&mask
  assert ndi.label(mask)[1]==1
  idx=np.full(X.shape,-1);idx[mask]=np.arange(mask.sum())
  pairs=[]
  for axis in (0,1):
   n=np.roll(idx,1,axis);ok=(n>=0)&mask
   pairs.append((idx[ok],n[ok]))
  a,c=[np.concatenate(g) for g in zip(*pairs)]
  w=sp.coo_matrix((np.ones(len(a)),(a,c)),shape=(mask.sum(),)*2).tocsr()
  lap=sp.csgraph.laplacian(w+w.T).tocsr()
  free=idx[mask&~sink&~src].astype(int)
  v=src[mask].astype(float)
  v[free]=la.spsolve(lap[free,:][:,free],-(lap@v)[free])
  i=(lap@v)[src[mask]].sum();assert i>0
  yield nom(p),1.724e-8/35e-6/i*1000
with open('resistance.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Carte','TVS','mOhm_20um','mOhm_10um'])
 for name,src in [('P1E','../../Cyclope-P1E/Dossier'),('A','essai-A'),('B','essai-B'),('C','essai-C')]:
  coarse=dict(mesure(src,.02))
  for d,r in mesure(src,.01):
   w.writerow([name,d,round(coarse[d],4),round(r,4)])
