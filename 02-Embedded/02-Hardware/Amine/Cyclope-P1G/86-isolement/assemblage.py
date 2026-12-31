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
def read(p):
 with open(p) as f:return {r['ref']:r for r in csv.DictReader(f,delimiter=';')}
avant=read('../85-interdit/positions.csv')
apres=read('positions.csv')
assert avant.items()<=apres.items()
obs={o.name:tree(o) for o in s.objects if o.type=='MESH'}
for n in sorted(set(apres)-set(avant)):
 r=apres[n]
 x,z,dx,dz,h=[float(r[k]) for k in ('x','z','dx','dz','h')]
 o=bloc('86 '+n,(x,5.95+h/2,z),(dx,h,dz),'AE884E')
 t=tree(o)
 for key,g in obs.items():
  if key!='F7 Carte':assert not t.overlap(g),(key,n)
 obs[n]=t
assert set(apres)-set(avant)=={"D5"}
parts={o.get("reference_pcb"):o for o in s.objects if o.get("reference_pcb")}
parts["C41"]["mpn"]="CL05B103KA5NNNC"
parts["R42"]["mpn"]="0402WGF2201TCE"
s.objects["83 R27"]["valeur"]="68"
s.objects["86 D5"]["mpn"]="1N4148WS"
s["variante"]="86 uniquement. J4.6 = INH, D5 sur EN."
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Diode.blend').resolve()))
