import bpy as b,csv
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
b.context.preferences.filepaths.save_version=0
s=b.context.scene
parts={o.get('reference_pcb'):o for o in s.objects if o.get('reference_pcb')}
assert len(parts)==158
for src,r in [("R101","R404"),("TP21","TP46")]:
 o=parts[src].copy();o.data=o.data.copy();o.name="P76 "+r;o["reference_pcb"]=r;b.context.collection.objects.link(o);parts[r]=o
for row in csv.DictReader(open('corps.csv'),delimiter=';'):
 r=row['ref'];o=parts[r]
 v=Vector([float(row[i]) for i in 'XYZ'])
 dim=Vector([float(row['d'+i]) for i in 'xyz'])
 if r in ['R404','TP46']:o.location=v;o.dimensions=dim
 else:assert (o.location-v).length<.001 and (o.dimensions-dim).length<.001,r
b.context.view_layer.update()
def tree(o):
 p=[o.matrix_world@v.co for v in o.data.vertices]
 return BVHTree.FromPolygons(p,[list(f.vertices) for f in o.data.polygons],epsilon=.000001)
for r in ['R404','TP46']:
 a=tree(parts[r])
 for o in s.objects:
  if o.type=='MESH' and o not in [parts[r],b.data.objects['PCB • contour KiCad']]:
   assert not a.overlap(tree(o)),o.name
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Depart.blend').resolve()))
# Balayer un outil cylindrique avant montage de la carte dans la coque.
import math
o=parts['TP46']
with open('acces.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['rayon_mm','directions','libres_sur_4mm','premier_obstacle'])
 for rad in (.22,.30,.40,.50,.60,.80,1.,1.2,1.5):
  hits=[]
  for j in range(72):
   ang=math.tau*j/72
   v=o.location+Vector((rad*math.cos(ang),-.04,rad*math.sin(ang)))
   for obj in parts.values():
    if tree(obj).ray_cast(v,Vector((0,-1,0)),4.)[0] is not None:
     hits.append(obj['reference_pcb']);break
  w.writerow([rad,72,72-len(hits),hits[0] if hits else ''])
