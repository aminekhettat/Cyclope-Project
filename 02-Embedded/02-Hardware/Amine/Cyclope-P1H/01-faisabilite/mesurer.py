"""Lire chaque maquette avec Blender en arrière-plan sans la sauvegarder."""
import bpy,csv,sys
from mathutils import Vector
from pathlib import Path
assert abs(bpy.context.scene.unit_settings.scale_length-.001)<1e-8
with open(sys.argv[-1],'w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Objet','Xmin','Xmax','Ymin','Ymax','Zmin','Zmax','Type'])
 for o in sorted(bpy.context.scene.objects,key=lambda t:t.name):
  if o.type not in ('MESH','CURVE'):continue
  pts=[o.matrix_world@Vector(p) for p in o.bound_box]
  w.writerow([o.name,*[round(fn(p[i] for p in pts),5) for i in range(3) for fn in (min,max)],o.type])
