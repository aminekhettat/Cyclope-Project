"""Reprendre les corps assemblés du lot 59 en gardant F.Cu au même appui."""
from mathutils.bvhtree import BVHTree
from itertools import product
from pathlib import Path
import bpy as b,csv
b.context.preferences.filepaths.save_version=0
s=b.context.scene
parts={o.get('reference_pcb'):o for o in s.objects if o.get('reference_pcb')}
assert len(parts)==157
pcb=b.data.objects['PCB • contour KiCad']
assert abs(pcb.dimensions.y-1)<1e-5
revers=[r['ref'] for r in csv.DictReader(open('corps.csv'),delimiter=';') if r['face']=='B']
ys={r:parts[r].location.y for r in revers}
def adapter(h):
 for r in revers:parts[r].location.y=ys[r]+h-1
 for v in pcb.data.vertices:
  if v.co.y>2:v.co.y=1.5+h
 pcb.data.update()
 b.context.view_layer.update()
 assert abs(pcb.dimensions.y-h)<.00001
 assert abs(parts['J1'].location.y-(3.1+h))<.00001
adapter(1.0196)
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-1080.blend').resolve()),copy=True)
for c in b.data.collections:c.hide_viewport=False
def arbre(o):
 return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(f.vertices) for f in o.data.polygons])
b.ops.mesh.primitive_cube_add(size=1)
plug=b.context.object
with open('insertion.csv','w') as f,open('contacts.csv','w') as g:
 w=csv.writer(f,delimiter=';',lineterminator='\n');a=csv.writer(g,delimiter=';',lineterminator='\n')
 w.writerow('pcb largeur epaisseur retrait dx dy dz obstacles'.split());a.writerow('pcb ref voisin faces'.split())
 for h in [.918,1.0196,1.122]:
  adapter(h)
  obs={o.name:arbre(o) for o in s.objects if o.type=='MESH' and not o.name.startswith('Bouchon') and o!=plug}
  for r in revers:
   for name,t in obs.items():
    if name==pcb.name or name==parts[r].name:continue
    q=obs[parts[r].name].overlap(t)
    if q:a.writerow([h,r,name,len(q)])
  for (l,e),recul,dx,dy,dz in product([(12,6),(12.8,6.6),(14,7)],[.05,.4,.7,1.],[-.15,0,.15],[-.15,0,.15],[-.2,0,.2]):
   plug.dimensions=(l,e,16);plug.location=(45+dx,3.1+h+dy,-11.45-recul-8+dz)
   b.context.view_layer.update()
   model=arbre(plug)
   w.writerow([h,l,e,recul,dx,dy,dz,', '.join(i for i,t in obs.items() if t.overlap(model)) or 'aucun'])
