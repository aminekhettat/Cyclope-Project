from essai178 import *
sys.path.insert(0,'../157-camera')
from cuivre import pins,vias
a,b=load(base),load(dest)
assert len(pins(a))==166 and pins(a)==pins(b)
assert len(vias(a))==318 and len(vias(b))==317 and set(vias(b))<set(vias(a))
assert {(n,p) for n,p,*_ in set(vias(a))-set(vias(b))}=={('AL1',(82.6,65.05))}
rows=[]
for n in cases:
 for j,(u,v) in enumerate(zip(copper(a,n)[0],copper(b,n)[0])):
  if u.symmetric_difference(v).area<1e-8:continue
  rows.append([n,j,u.area,v.area,v.difference(u).area,u.difference(v).area])
  assert n in ('AL1','V33','GND')
with open('Surfaces.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net Couche Avant_mm2 Apres_mm2 Ajout_mm2 Retrait_mm2'.split());w.writerows(rows)
for r in rows:print(*r)
