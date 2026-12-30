import bpy,csv
from mathutils import Vector
with open('enveloppes.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['objet','xmin','xmax','ymin','ymax','zmin','zmax'])
 for o in bpy.context.scene.objects:
  if o.type!='MESH':continue
  pts=[o.matrix_world@Vector(v) for v in o.bound_box]
  w.writerow([o.name]+[round(fn(x[i] for x in pts),3) for i in range(3) for fn in (min,max)])
