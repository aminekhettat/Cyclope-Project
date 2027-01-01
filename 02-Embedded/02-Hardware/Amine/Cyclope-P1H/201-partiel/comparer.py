from carte import *
sys.path.insert(0,'../157-camera')
from cuivre import pins,vias
a,b=load(base),load(dest)
assert len(pins(a))==166 and pins(a)==pins(b)
assert len(vias(a))==318 and len(vias(b))==318 and vias(b)==vias(a)
rows=[]
for n in cases:
 for j,(u,v) in enumerate(zip(copper(a,n)[0],copper(b,n)[0])):
  if u.symmetric_difference(v).area<1e-8:continue
  rows.append([n,j,u.area,v.area,v.difference(u).area,u.difference(v).area])
  if n=="V33" and j==2:
   for geom in sh.get_parts(u.symmetric_difference(v)):print("V33",geom.area,geom.bounds,flush=True)
   assert u.symmetric_difference(v).area<1e-6 and u.hausdorff_distance(v)<.00001
  else:assert n=="DVDD" and j in (0,2)
with open('Surfaces.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net Couche Avant_mm2 Apres_mm2 Ajout_mm2 Retrait_mm2'.split());w.writerows(rows)
for r in rows:print(*r)
