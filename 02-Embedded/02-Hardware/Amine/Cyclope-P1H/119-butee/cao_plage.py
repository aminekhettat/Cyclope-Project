"""Étude sur H118. Représentation simplifiée avec une réservation pour la languette."""
import bpy,math,csv
from mathutils import Vector
from pathlib import Path
assert Path(bpy.data.filepath).name=='Axe.blend'
sc=bpy.context.scene
def bounds(o):
 p=[o.matrix_world@Vector(v) for v in o.bound_box]
 return [fn(q[i] for q in p) for i in range(3) for fn in (min,max)]
def block(name,a,color,wire=False):
 bpy.ops.mesh.primitive_cube_add(size=1,location=[sum(a[i:i+2])/2 for i in (0,2,4)])
 o=bpy.context.object;o.name=name;o.color=color;o.dimensions=[a[i+1]-a[i] for i in (0,2,4)]
 if wire:o.display_type='WIRE'
def gap(a,b):
 d=[max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4)]
 return math.hypot(*(max(x,0) for x in d)) if max(d)>=0 else max(d)
for o in list(sc.objects):
 if o.name.startswith('CAM1'):
  m=o.matrix_world.copy();m.translation.y-=1 if ('courbe' in o.name or o.name in ('CAM1 flex','CAM1 contacts')) else 1.50841;o.matrix_world=m
 if o.name.startswith('Cadre'):
  o.data=o.data.copy()
  for v in o.data.vertices:
   p=o.matrix_world@v.co
   if abs(abs(p.y)-4.5)<.001:
    p.y-=1.50841;v.co=o.matrix_world.inverted()@p
  o.data.update()

for name in ['CAM1 contacts','CAM1 flex']:
 o=sc.objects[name];o.data=o.data.copy()
 for v in o.data.vertices:
  p=o.matrix_world@v.co
  if p.x>12:p.x-=.50841;v.co=o.matrix_world.inverted()@p
 o.data.update()
block('Col droit',[5.14,5.26,2.49159,3,-5.25,.75],(.7,.35,.03,1))
bpy.data.objects.remove(sc.objects['J2'],do_unlink=True)
x=16.550;z=-2.25
body=(.05,.32,.54,1);orange=(.99,.36,.1,1)
block('J2 base',[x-4.4,x+1.2,4.3,4.85,z-7.55,z+7.55],body)
block('J2 haut',[x-4.4,x+1.2,5.15,6.3,z-7.55,z+7.55],body)
block('J2 butée',[x,x+1.2,4.85,5.15,z-7.55,z+7.55],body)
for n,l,u in [('gauche',-7.55,-6.285),('droite',6.285,7.55)]:
 block('J2 '+n,[x-4.4,x,4.85,5.15,z+l,z+u],body)
block('Verrou ouvert indicatif',[x-4.4,x,6.3,9.1,z-7.55,z+7.55],orange,True)
block('J3 indicatif',[20.35,25.75,4.3,5.7,-2.85,1.45],body)
block('Guide J3',[20.05,26.05,5.7,7,-3.7,2.3],orange,True)
block('B3 indicatif',[23.5,28.5,4.3,6.3,3,7],body)
bpy.context.view_layer.update()
env={o.name:bounds(o) for o in sc.objects if o.type=='MESH'}
assert abs(env['CAM1 contacts'][1]-16.55)<.001
assert abs(env['CAM1 contacts'][2]-4.85)<.001
assert abs(env['Cadre'][3]+6.00841)<.001 and abs(env['Cadre.001'][2]-2.99159)<.001
with open('jeux_plage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['mobile','obstacle','jeu_mm'])
 for n in ('CAM1 contacts','CAM1 flex','J2 haut','Verrou ouvert indicatif','Guide J3','CAM1 acier'):
  for k,v in env.items():
   if k==n:continue
   w.writerow([n,k,round(gap(env[n],v),5)])
sc.display.shading.color_type='OBJECT'
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(Path('Plage.blend').resolve()),copy=True,compress=True)
