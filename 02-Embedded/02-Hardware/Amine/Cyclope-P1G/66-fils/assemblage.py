"""Coque du lot 63, cartes et trajets nominaux. Millimètres."""
import sys
rayon=float(sys.argv[-1]) if '--' in sys.argv else .18
from pathlib import Path
import bpy as b,csv,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
b.context.preferences.filepaths.save_version=0
s=b.context.scene
def tree(o):
 p=[o.matrix_world@v.co for v in o.data.vertices]
 return BVHTree.FromPolygons(p,[list(f.vertices) for f in o.data.polygons])
def bloc(n,loc,d,color='18786F'):
 b.ops.mesh.primitive_cube_add(size=1,location=loc)
 o=b.context.object;o.dimensions=d;o.name=n
 m=b.data.materials.get(color) or b.data.materials.new(color)
 m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(color)]+[1];o.data.materials.append(m)
 b.context.view_layer.update()
 return o
def lire(name):return {r['ref']:r for r in csv.DictReader(open(name),delimiter=';')}
old=lire('../24-detrompage/positions.csv')
extras=[]
for ref,r in lire('positions.csv').items():
 if ref in old:
  assert r==old[ref],ref
  continue
 x,z,dx,dz,h=[float(r[k]) for k in ('x','z','dx','dz','h')]
 if ref.startswith('J'):dx=dz=1.0
 assert z-dz/2>-10.8 and z+dz/2<8
 extras.append(bloc('F7 '+ref,(x,5.95+h/2,z),(dx,h,dz),'AE884E'))
for sign,label in [(-1,'A'),(1,'B')]:
 def box(r,x,y,z,dx,dy,dz,c):
  extras.append(bloc('T66 '+label+' '+r,(x,y*sign,z),(dx,dy,dz),c))
 box('résine',31,7.7,-4,10,.2,10,'C1A269')
 box('circuit',31,7.2,-4,10,.8,10,'197766')
 box('RT1',30,6.3,-4,.9,1,1.7,'DA773D')
 for j in (1,2):box('J'+str(j),33.5,6.5,-4+sign*(3-2*j)*2.8,1.5,.6,1.5,'DEBE84')
sep=b.data.objects['Séparation isolante']
for i,z in enumerate((-5.1,.6)):
 cutter=bloc('ouverture',(52.9,7.18,z),(1.6,1.54,1.85))
 mod=sep.modifiers.new('Passage'+str(i),'BOOLEAN');mod.operation='DIFFERENCE';mod.object=cutter;mod.solver='EXACT'
 b.context.view_layer.objects.active=sep
 b.ops.object.modifier_apply(modifier=mod.name)
 b.data.objects.remove(cutter,do_unlink=True)
b.context.view_layer.update()
base={o.name:tree(o) for o in s.objects if o.type=='MESH'}
errors=[]
for i,o in enumerate(extras):
 for p in extras[:i]:
  if o.name.startswith('T66 ') or p.name.startswith('T66 '):continue
  if base[o.name].overlap(base[p.name]):errors.append((o.name,p.name))
for o in extras:
 for n,t in base.items():
  if n==o.name or n=='F7 Carte' or n.startswith('T66 ') or n=='Couvercle':continue
  if t.overlap(base[o.name]):errors.append((o.name,n))
def fil(name,pts,sign):
 pts=list(map(Vector,pts));path=[pts[0]]
 for p,q,r in zip(pts,pts[1:],pts[2:]):
  l=min(1.,.43*(p-q).length,.43*(r-q).length)
  a=q+l*(p-q).normalized();c=q+l*(r-q).normalized()
  for i in range(9):
   t=i/8;path.append(a*(1-t)**2+q*(2*t*(1-t))+c*t*t)
 path.append(pts[-1])
 curve=b.data.curves.new(name,'CURVE');curve.dimensions='3D';curve.bevel_depth=rayon;curve.bevel_resolution=3;curve.use_fill_caps=True
 poly=curve.splines.new('POLY');poly.points.add(len(path)-1)
 for v,p in zip(poly.points,path):v.co=(*p,1)
 o=b.data.objects.new(name,curve);s.collection.objects.link(o)
 b.ops.object.select_all(action='DESELECT');o.select_set(True);b.context.view_layer.objects.active=o;b.ops.object.convert(target='MESH')
 o=b.context.object;t=tree(o)
 for n,g in base.items():
  if n in [start,end]:continue
  if t.overlap(g):errors.append((o.name,n))
 base[name]=t
 return sum((p-q).length for p,q in zip(path,path[1:]))
with open('faisceau.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['départ','arrivée','longueur_axe_mm'])
 for i in range(4):
  sign=-1 if i<2 else 1;j=i%2;z0=-4+sign*(1-2*j)*2.8
  z=(-5.1 if i<2 else .6)+(j-.5)*.66*(1 if i<2 else -1)
  start='T66 '+('A' if i<2 else 'B')+' J'+str(j+1);end='F7 J'+str(i+2)
  pts=[(33.5,sign*6.45,z0),(35,sign*5.9,z0),(39,sign*5.9,z)]
  if i<2:
   x=[73.15,75.4][j]
   pts += [(48,-5.9,z),(51.7,-5.9,z),(51.7,7.15,z),(71,7.38,z),(x,7.38,z),(x,7.38,-8.6),(x,6.48,-9.55)]
  else:
   pts += [(39.85,7.1,z),(55,7.1,z),(57,6.94+.56*j,z),(59,6.94+.56*j,[-.4,1.6][j]),(60.6,6.48,[-.4,1.6][j])]
  w.writerow([start,end,round(fil('Paire '+str(i),pts,sign),3)])
print('Conflits',errors)
assert not errors
if rayon==.18:b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Fils.blend').resolve()))
