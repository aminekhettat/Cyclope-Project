"""Audit des surfaces qui se traversent ou se touchent. Contrôle complémentaire du jeu."""
from mathutils.bvhtree import BVHTree
import bpy as b,csv,itertools
for col in b.data.collections:col.hide_viewport=False
b.context.view_layer.update()
def arbre(o):
 return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(f.vertices) for f in o.data.polygons])
obs={o.name:arbre(o) for o in b.context.scene.objects if o.type=='MESH'}
with open('contacts.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['A','B','paires_faces'])
 for i,j in itertools.combinations(sorted(obs),2):
  n=len(obs[i].overlap(obs[j]))
  if n:w.writerow([i,j,n])
