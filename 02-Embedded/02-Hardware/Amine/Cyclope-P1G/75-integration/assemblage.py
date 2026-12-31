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
for sens,n in [(-1,'Longeron porteur'),(1,'Longeron porteur.001')]:
 longeron=s.objects[n]
 enlever(longeron,56.15,sens*2.85,11.4,3.55,2.1,2.5)
 if sens==1:
  for x in [63.14,72.54]:enlever(longeron,x,2.6,11.4,2.6,1.15,2.5)
enlever(s.objects['Séparation isolante'],52.9,0,10.87,2,7.8,1.45)
base={o.name:tree(o) for o in s.objects if o.type=='MESH' and o!=carte}
with open('jeux.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['repere','jeu_nominal_mm','reste_0.5','reste_1.0','reste_1.5'])
 for row in csv.DictReader(open('corps.csv'),delimiter=';'):
  r=row['ref'];x,y,dx,dy,h=[float(row[k]) for k in ('x','y','dx','dy','h')]
  assert 55<x-dx/2<x+dx/2<89 and abs(y)+dy/2<4
  o=bloc('75 '+r,(x,y,face-h/2),(dx,dy,h),{'J':'DAA646','C':'B98544','R':'4A596A','U':'213A46'}[r[0]])
  t=tree(o)
  for n,a in base.items():assert not t.overlap(a),(r,n)
  base[o.name]=t
  w.writerow([r,*[round(face-plafond-h-i,3) for i in [0,.5,1,1.5]]])
for r,x,y,depart in [('J11',56.55,2.7,2.7),('J12',56.55,0,0),('J13',59.45,-.15,-1.35),('J14',56.55,-2.7,-2.7)]:
 pts=[(50,depart,10.87),(54,depart,10.87),(x-1,depart,10.87),(x-.4,y,10.9),(x,y,11.38)]
 curve=b.data.curves.new(r,'CURVE');curve.dimensions='3D';curve.bevel_depth=.22;curve.bevel_resolution=4;curve.use_fill_caps=True
 poly=curve.splines.new('POLY');poly.points.add(len(pts)-1)
 for v,p in zip(poly.points,pts):v.co=(*p,1)
 o=b.data.objects.new('Faisceau 75 '+r,curve);s.collection.objects.link(o)
 b.ops.object.select_all(action='DESELECT');o.select_set(True);b.context.view_layer.objects.active=o;b.ops.object.convert(target='MESH')
 t=tree(b.context.object)
 for n,g in base.items():
  if n!='75 '+r:assert not t.overlap(g),(r,n)
 base[r]=t
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Commandes.blend').resolve()))
