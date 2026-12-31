import bpy as b,csv
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
b.context.preferences.filepaths.save_version=0
s=b.context.scene
def tree(o):
 p=[o.matrix_world@v.co for v in o.data.vertices]
 return BVHTree.FromPolygons(p,[list(f.vertices) for f in o.data.polygons])
def bloc(n,loc,d,color):
 b.ops.mesh.primitive_cube_add(size=1,location=loc)
 o=b.context.object;o.dimensions=d;o.name=n
 m=b.data.materials.get(color) or b.data.materials.new(color)
 m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(color)]+[1];o.data.materials.append(m)
 b.context.view_layer.update()
 return o
carte=s.objects['Carte de commande']
batt=next(o for o in s.objects if o.name.startswith('Volume cellule'))
plafond=max((batt.matrix_world@Vector(p)).z for p in batt.bound_box)
face=min((carte.matrix_world@Vector(p)).z for p in carte.bound_box)
assert abs(plafond-9.4)<.001 and abs(face-11.9)<.001
for r in ['R11','C3']:
 row=next(i for i in csv.DictReader(open('corps.csv'),delimiter=';') if i['ref']==r)
 x,y,dx,dy,h=[float(row[k]) for k in ('x','y','dx','dy','h')]
 if r=='R11':
  o=s.objects['75 R11'];o.location=(x,y,face-h/2);o.name='77 R11'
 else:o=bloc('77 C3',(x,y,face-h/2),(dx,dy,h),'B98544')
 b.context.view_layer.update()
 t=tree(o)
 for q in s.objects:
  if q.type=='MESH' and q not in [carte,o]:assert not t.overlap(tree(q)),q.name
 print(r,round(face-h-plafond,3))
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Filtre.blend').resolve()))
