"""Adapter uniquement une copie de la maquette de contrôle H35."""
import bpy,sys,csv,math
from mathutils import Vector
from pathlib import Path
assert Path(bpy.data.filepath).name=='Pack.blend'
o=bpy.data.objects
def setbox(obj,x,X,y,Y,z,Z):
 obj.location=((x+X)/2,(y+Y)/2,(z+Z)/2)
 obj.dimensions=(X-x,Y-y,Z-z)
 bpy.context.view_layer.update()
 p=[obj.matrix_world@Vector(v) for v in obj.bound_box]
 b=[round(f(v[i] for v in p),4) for i in range(3) for f in (min,max)]
 assert b==[round(a,4) for a in [x,X,y,Y,z,Z]],(obj.name,b)
 return b
def create(name):
 bpy.ops.mesh.primitive_cube_add(size=1)
 obj=bpy.context.object;obj.name=name;obj.display_type='WIRE'
 return obj
with open('pack.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['mode','objet','Xmin','Xmax','Ymin','Ymax','Zmin','Zmax','jeu_vers_moins7','jeu_vers_plus7'])
 for mode,dy in [('initial',0),('dilate',.55)]:
  for name,co in [('LP112442 nominal',(56,98,-5.1-dy,5.9+dy,-12,12)),('Adhésif hypothèse',(56,80,-5.2-dy,-5.1-dy,-2.5,2.5)),('CTN hypothèse',(54,80,-5.9-dy,-5.2-dy,-2.5,2.5))]:
   obj=o[name] if not dy else create(name+' +10%')
   b=setbox(obj,*co)
   w.writerow([mode,name,*b,round(7+b[2]-.5,3),round(7-b[3]-.5,3)])
 pcm=create('PCM réserve')
 b=setbox(pcm,54,56,-4.8,5.6,-11,11)
 w.writerow(['initial','PCM',*b,round(7+b[2]-.5,3),round(7-b[3]-.5,3)])
for name,objname in [('LP112442 nominal','LP112442 cellule'),('CTN hypothèse','MF55 enveloppe')]:o[name].name=objname
bpy.ops.wm.save_as_mainfile(filepath=str(Path.cwd()/'MF55.blend'),compress=True,copy=True)
