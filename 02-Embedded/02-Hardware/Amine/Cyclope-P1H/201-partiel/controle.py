"""Contrôle du voisinage du renfort après relecture de la carte enregistrée."""
from carte import *
from collections import Counter
import hashlib
def patrimoine(path):
 return {p.relative_to(path):hashlib.sha256(p.read_bytes()).digest() for p in path.rglob('*') if p.is_file() and p.name!=file}
assert patrimoine(base)==patrimoine(dest)
a,b=load(base),load(dest)
assert b.GetCopperLayerCount()==4 and b.GetDesignSettings().GetBoardThickness()==1000000
def autres(b):
 return Counter((t.GetNetname(),t.GetLayer(),xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth()) for t in b.GetTracks() if not isinstance(t,k.PCB_VIA) and t.GetNetname()!='DVDD')
assert autres(a)==autres(b)
def contour(b):
 return sh.union_all(sh.get_parts(sh.polygonize([LineString([xy(d.GetStart()),xy(d.GetEnd())]) for d in b.GetDrawings() if d.GetLayer()==k.Edge_Cuts])))
bord=contour(b);assert bord.area>980 and contour(a).equals(bord)
zone,=[p for z in b.FindFootprintByReference('U4').Zones() for p in poly(z.Outline())]
assert zone.bounds==(74.,41.95,122.,62.95)
avant,apres=[copper(q,'DVDD')[0] for q in (a,b)]
diff=[v.difference(u) for u,v in zip(avant,apres)]
assert diff[1].area+diff[3].area<1e-8
for n in ('GND','V33'):
 for i,(u,v) in enumerate(zip(copper(a,n)[0],copper(b,n)[0])):
  if n=='V33' and i==2:assert u.symmetric_difference(v).area<1e-6 and u.hausdorff_distance(v)<.00001
  else:assert u.symmetric_difference(v).area<1e-8
rows=[]
for j in [0,2]:
 delta=diff[j]
 if delta.is_empty or delta.area<1e-8:continue
 print("Analyse",bord.geom_type,bord.area,delta.bounds,bord.covers(delta),bord.boundary.distance(delta),zone.distance(delta),flush=True)
 assert bord.covers(delta) and delta.distance(bord.boundary)>.5 and delta.distance(zone)>.5
 print('Couche',j,'bord',delta.distance(bord.boundary),'antenne',delta.distance(zone))
for t in b.GetTracks():
 if isinstance(t,k.PCB_VIA) or t.GetLayer()!=k.B_Cu:continue
 path=LineString([xy(t.GetStart()),xy(t.GetEnd())])
 trace=path.buffer(t.GetWidth()/2e6)
 overlap=trace.intersection(diff[2]).area
 if overlap>1e-8:
  rows.append([t.GetNetname(),*xy(t.GetStart()),*xy(t.GetEnd()),overlap,path.intersection(diff[2]).length])
with open('Voisinage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net x y u v Recouvrement_ajoute_mm2 Axe_mm'.split());w.writerows(sorted(rows))
print('Projections',len(rows),sorted(set(r[0] for r in rows)))
