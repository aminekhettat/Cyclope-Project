"""Contrôle des deux réserves modifiées dans le repère du lot 54, en mm."""
import bpy as b,csv
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
s=b.context.scene
b.context.preferences.filepaths.save_version=0
hidden=[c for c in b.data.collections if c.hide_viewport]
for c in hidden:c.hide_viewport=False
b.context.view_layer.update()
objs=b.data.objects
sep=objs['Séparation isolante']
iso=objs['Isolation pack']
cell=objs['Volume cellule 1S • enveloppe de travail']
def bounds(o):
 return [(min(x),max(x)) for x in zip(*(o.matrix_world@Vector(v) for v in o.bound_box))]
def overlap(a,b):
 return [round(min(v,y)-max(u,x),5) for (u,v),(x,y) in zip(bounds(a),bounds(b))]
print('Recouvrement initial',overlap(iso,cell))
assert abs(overlap(iso,cell)[0]-2.8)<.001
iso.dimensions=(.25,9.1,21.5)
iso.location=(53.525,0,-1.6)
b.ops.mesh.primitive_cube_add(size=1,location=(32,-5.6,-4))
pad=b.context.object
pad.name='Pont 57 • essai sur mannequin uniquement'
pad.dimensions=(24,4.4,13)
mat=b.data.materials.new('Essai 57')
mat.diffuse_color=(.05,.55,.37,1)
pad.data.materials.append(mat)
b.context.view_layer.update()
assert abs(overlap(iso,cell)[0]+.25)<.001
def geom(o):
 ob=o.evaluated_get(b.context.evaluated_depsgraph_get());m=ob.to_mesh()
 pts=[ob.matrix_world@v.co for v in m.vertices]
 t=BVHTree.FromPolygons(pts,[list(p.vertices) for p in m.polygons],epsilon=.00001)
 ob.to_mesh_clear()
 return t,pts
g={o.name:geom(o) for o in s.objects if o.type=='MESH'}
with open('contacts.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['volume','voisin','dx','dy','dz','faces'])
 for a in [iso,pad]:
  for n,(tree,pts) in g.items():
   if n==a.name:continue
   depth=overlap(a,objs[n])
   if min(depth)<-.501:continue
   hits=len(tree.overlap(g[a.name][0]))
   w.writerow([a.name,n,*depth,hits])
   if hits:assert min(depth)<.001,(a.name,n,depth)
   assert not any(all(lo+.0001<p[j]<hi-.0001 for j,(lo,hi) in enumerate(bounds(a))) for p in pts),n
for a,c,axis in [(pad,'Diffuseur à qualifier',1),(pad,'Couvercle',1),(iso,sep.name,0)]:
 assert abs(overlap(a,objs[c])[axis])<.001
 assert g[a.name][0].overlap(g[c][0])
for c in hidden:c.hide_viewport=True
pad.hide_viewport=True;pad.hide_render=True
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Jeux.blend').resolve()))
