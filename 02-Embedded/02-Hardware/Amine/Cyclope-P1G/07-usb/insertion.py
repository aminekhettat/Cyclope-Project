"""Tester en 3D la course d'un surmoulage extrême jusqu'au plan de bouche supposé."""
from mathutils.bvhtree import BVHTree
import bpy as b, csv
for c in b.data.collections:c.hide_viewport=False
b.context.view_layer.update()
def arbre(o):
 return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(f.vertices) for f in o.data.polygons])
obs={o.name:arbre(o) for o in b.context.scene.objects if o.type=='MESH' and not o.name.startswith('Bouchon')}
b.ops.mesh.primitive_cube_add(size=1)
plug=b.context.object
with open('insertion.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['largeur','epaisseur','retrait_sur_moulage','intersections'])
 for largeur,ep in [(12,6),(12.8,6.6),(14,7)]:
  for recul in [.05,.4,.7,1.0]:
   plug.dimensions=(largeur,ep,12)
   plug.location=(45,4.1,-11.45-recul-6)
   b.context.view_layer.update()
   model=arbre(plug)
   w.writerow([largeur,ep,recul,', '.join(i for i,t in obs.items() if t.overlap(model)) or 'aucune'])
