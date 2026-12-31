from pathlib import Path
import bpy as b,csv
from mathutils.bvhtree import BVHTree
b.context.preferences.filepaths.save_version=0
s=b.context.scene
def tree(o):
 p=[o.matrix_world@v.co for v in o.data.vertices]
 return BVHTree.FromPolygons(p,[list(f.vertices) for f in o.data.polygons])
base=[(o.name,tree(o)) for o in s.objects if o.type=='MESH']
def bloc(n,loc,d,color):
 b.ops.mesh.primitive_cube_add(size=1,location=loc)
 o=b.context.object;o.dimensions=d;o.name=n
 m=b.data.materials.get(color) or b.data.materials.new(color)
 m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(color)]+[1];o.data.materials.append(m)
 b.context.view_layer.update()
 a=tree(o)
 for name,t in base:
  if a.overlap(t):print('collision',n,name);collisions.append((n,name))
collisions=[]
for sign,label in [(-1,'A'),(1,'B')]:
 def box(r,x,y,z,dx,dy,dz,c):
  bloc('T65 '+label+' '+r,(31+(x-8.5)*sign,y*sign,-4+(5-z)),(dx,dy,dz),c)
 box('résine',8.5,7.7,5,17,.2,10,'C1A269')
 box('circuit',8.5,7.2,5,17,.8,10,'197766')
 for r in csv.DictReader(open('corps.csv'),delimiter=';'):
  x,y,dx,dy,h=[float(r[k]) for k in ('x','y','dx','dy','h')]
  box(r['ref'],x,6.8-h/2,y,dx,h,dy,'DA773D' if r['ref']=='RT1' else '212932')
if not collisions:b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Tempe.blend').resolve()))
assert not collisions
