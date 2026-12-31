import bpy as b,csv
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
b.context.preferences.filepaths.save_version=0
s=b.context.scene
parts={o.get('reference_pcb'):o for o in s.objects if o.get('reference_pcb')}
assert len(parts)==157
o=parts['R101'].copy();o.data=o.data.copy();o.name='P63 R125';o['reference_pcb']='R125';b.context.collection.objects.link(o);parts['R125']=o
for row in csv.DictReader(open('corps.csv'),delimiter=';'):
 r=row['ref'];o=parts[r]
 v=Vector([float(row[i]) for i in 'XYZ'])
 dim=Vector([float(row['d'+i]) for i in 'xyz'])
 if r in ['R125']:o.location=v;o.dimensions=dim
 else:assert (o.location-v).length<.001 and (o.dimensions-dim).length<.001,r
b.context.view_layer.update()
def tree(o):
 p=[o.matrix_world@v.co for v in o.data.vertices]
 return BVHTree.FromPolygons(p,[list(f.vertices) for f in o.data.polygons],epsilon=.000001)
for r in ['R125']:
 a=tree(parts[r])
 for o in s.objects:
  if o.type=='MESH' and o not in [parts[r],b.data.objects['PCB • contour KiCad']]:
   assert not a.overlap(tree(o)),o.name
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Double.blend').resolve()))
