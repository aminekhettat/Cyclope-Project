import bpy as b,math,csv,sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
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
def enlever(o,x,y,z,dx,dy,dz):
 cutter=bloc('outil',(x,y,z),(dx,dy,dz),'EEEEEE')
 b.context.view_layer.objects.active=cutter
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 m=cutter.modifiers.new('Rayon','BEVEL');m.width=.22;m.segments=4
 b.ops.object.modifier_apply(modifier=m.name)
 b.context.view_layer.objects.active=o
 m=o.modifiers.new('Passage','BOOLEAN');m.operation='DIFFERENCE';m.solver='EXACT';m.object=cutter
 b.ops.object.modifier_apply(modifier=m.name)
 b.data.objects.remove(cutter,do_unlink=True)
for o in list(s.objects):
 if o.name.startswith(('75 ','77 ','78 J11 ','78 J12 ','78 J13 ','78 J14 ')):b.data.objects.remove(o,do_unlink=True)
restore=['Séparation isolante','Longeron porteur','Longeron porteur.001']
for name in restore:b.data.objects.remove(s.objects[name],do_unlink=True)
with b.data.libraries.load(str(Path('../66-fils/Cyclope-Fils.blend').resolve())) as (a,d):
 d.objects=restore[:]
for o in d.objects:s.collection.objects.link(o)
b.context.view_layer.update()
enlever(s.objects['Séparation isolante'],52.9,7.15,4.05,2,1.64,1.6)
obs={o.get('reference_pcb') or o.name:tree(o) for o in s.objects if o.type=='MESH'}
for r in csv.DictReader(open('positions.csv'),delimiter=';'):
 n=r['ref']
 if n not in ['U8','U9','C16','C17','C18','R26','J6']:continue
 x,z,dx,dz,h=[float(r[k]) for k in ('x','z','dx','dz','h')]
 if n=='J6':dx=dz=1.
 o=bloc('79 '+n,(x,5.95+h/2,z),(dx,h,dz),'AE884E')
 t=tree(o)
 for key,g in obs.items():
  if key!='F7 Carte':assert not t.overlap(g),(key,n)
 obs[n]=t
def arrondi(pts):
 pts=list(map(Vector,pts));res=[pts[0]];rmin=100.
 for a,m,c in zip(pts,pts[1:],pts[2:]):
  u=(a-m).normalized();v=(c-m).normalized()
  t=u.angle(v)/2
  if t>1.5707:continue
  l=min((.89 if a==pts[0] else .49)*(a-m).length,.49*(c-m).length,2.1/math.tan(t))
  r=l*math.tan(t);rmin=min(r,rmin)
  k=m+(u+v).normalized()*(r/math.sin(t))
  A=m+l*u-k;B=m+l*v-k
  for i in range(25):res.append(k+r*A.normalized().slerp(B.normalized(),i/24))
 res.append(pts[-1])
 return res,rmin
pts=[(38.65,1.47,-3.9),(38.65,-1.35,-3.9),(38.65,-1.35,5),(46,-1.35,8.75),(46,5.5,8.75),(46,7.06,4.05),(58,7.06,4.05),(60.65,6.45,4.05)]
points,rayon=arrondi(pts)
dist=sum((p-q).length for p,q in zip(points,points[1:]))
with open('passage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['liaison','axe_mm','rayon_mm','diametre_mm','collisions'])
 for diam in [.84,.64,.44]:
  curve=b.data.curves.new('WDI','CURVE');curve.dimensions='3D';curve.bevel_depth=diam/2;curve.bevel_resolution=5;curve.use_fill_caps=True
  poly=curve.splines.new('POLY');poly.points.add(len(points)-1)
  for v,p in zip(poly.points,points):v.co=(*p,1)
  o=b.data.objects.new('79 WDI',curve);s.collection.objects.link(o)
  b.ops.object.select_all(action='DESELECT');o.select_set(True);b.context.view_layer.objects.active=o;b.ops.object.convert(target='MESH')
  o=b.context.object;t=tree(o)
  hits=[n for n,g in obs.items() if n not in ('TP46','J6') and t.overlap(g)]
  print(diam,dist,rayon,hits)
  w.writerow(['TP46 J6',round(dist,3),round(rayon,3),diam,','.join(hits)])
  if diam>.44:b.data.objects.remove(o,do_unlink=True)
  else:o.data.materials.append(b.data.materials['J13'])
  if '--audit' in sys.argv:assert not hits
if '--audit' in sys.argv:b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Local.blend').resolve()))
