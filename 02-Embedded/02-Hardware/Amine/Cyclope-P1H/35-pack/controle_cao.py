from pathlib import Path
import csv,math,sys,hashlib
import bpy
from mathutils import Vector
src=Path(bpy.data.filepath)
assert hashlib.sha256(src.read_bytes()).hexdigest()=='d11c1f6d4b5877e82b37897fbfe810a15c3039da8f30c990d221764734c02edb'
assert abs(bpy.context.scene.unit_settings.scale_length-.001)<1e-8
def bounds(obj):
 p=[obj.matrix_world@Vector(v) for v in obj.bound_box]
 return [round(f(v[i] for v in p),5) for i in range(3) for f in [min,max]]
def box(n,x0,x1,y0,y1,z0,z1):
 bpy.ops.mesh.primitive_cube_add(size=1,location=((x1+x0)/2,(y1+y0)/2,(z1+z0)/2))
 obj=bpy.context.object
 obj.name=n
 obj.dimensions=(x1-x0,y1-y0,z1-z0)
 bpy.context.view_layer.update()
 return obj
def gap(a,b):
 d=[max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4)]
 return math.sqrt(sum(max(0,x)**2 for x in d)) if max(d)>0 else max(d)
obs={o.name:bounds(o) for o in bpy.context.scene.objects if o.type=='MESH'}
assert obs['Carte']==[9,51,3.3,4.3,-12,7]
assert obs['LP112442 nominal']==[54,96,-5.5,5.5,-12,12]
for o in bpy.context.scene.objects:
 if o.type=='CURVE':o.hide_render=True;o.hide_set(True)
# Conservative swept volume. Envelope includes the full plug width.
sys.path.insert(0,str(Path.cwd()))
from trajet import obstacles,pts
for name,b in obstacles():
 obs[name]=b
 if b[0]<54 and b[1]>23 and b[4]<1.5 and b[5]>-2.6:
  env=box(name,*b)
  env.display_type='WIRE'
x=22
j=box('J3 ACH accouple',x-2.15,x+2.15,4.3,5.7,-3.1,2.3)
jbound=bounds(j)
with open('jeux.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Pièce','Obstacle','Jeu_mm'])
 for name,b in obs.items():w.writerow(['ACH',name,round(gap(jbound,b),4)])
 # Three wires, cosine ramps, envelope evaluated every 0.05 mm.
 for i in range(3):
  curve=bpy.data.curves.new('AWG28','CURVE');curve.dimensions='3D';curve.bevel_depth=.315;curve.bevel_resolution=4
  spline=curve.splines.new('POLY')
  points=pts(i,6.4,-.35)
  spline.points.add(len(points)-1)
  for p,co in zip(spline.points,points):p.co=(*co,1)
  o=bpy.data.objects.new('Fil '+str(i+1),curve);bpy.context.collection.objects.link(o)
  for name,b in obs.items():
   if name=='LP112442 nominal':continue
   def dist(p):
    return math.sqrt(sum(max(b[2*k]-v,v-b[2*k+1],0)**2 for k,v in enumerate(p)))
   w.writerow([o.name,name,round(min(dist(p) for p in points)-.315-.028,4)])
  print('Longueur axe',sum(math.dist(a,b) for a,b in zip(points,points[1:])))
# Save as separate study only.
bpy.ops.wm.save_as_mainfile(filepath=str(Path.cwd()/'Pack.blend'),compress=True,copy=True)
