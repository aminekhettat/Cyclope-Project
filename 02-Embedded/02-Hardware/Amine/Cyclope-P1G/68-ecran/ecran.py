"""Ouvrir la géométrie 66 avec Blender en arrière-plan."""
import bpy as b
from mathutils import Vector
from mathutils.bvhtree import BVHTree
b.context.preferences.filepaths.save_version=0
def tree(o):
 p=[o.matrix_world@v.co for v in o.data.vertices]
 return BVHTree.FromPolygons(p,[list(f.vertices) for f in o.data.polygons])
def bloc(n,x,y,z,l,w,h):
 b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z))
 o=b.context.object;o.dimensions=(l,w,h);o.name='68 '+n
 o.color=(.1,.65,.6,1)
 b.context.view_layer.update()
 return o
scene=b.context.scene
base={o.name:tree(o) for o in scene.objects if o.type=='MESH' and not o.name.startswith(('Patin ','Pont ','Lame '))}
with open('jeux.txt','w') as f:
 for s in (1,-1):
  for g in (2,4.5):
   pieces=[bloc('écran',27,s*(9+g+.6),0,46,1.2,22)]
   for x in (7,47):
    for z in (-8,8):
     pieces.append(bloc('cale',x,s*(9+g/2),z,4,g,3))
   for o in pieces:
    t=tree(o)
    for n,tr in base.items():
     if n in ('Couvercle','Corps creux') and o!=pieces[0]:continue
     assert not tr.overlap(t),(n,o.name)
   print('Y',s,'jeu',g,'saillie',g+1.2,'volume mm3',round(sum(o.dimensions.x*o.dimensions.y*o.dimensions.z for o in pieces),2),'écart X patin 4 mm',file=f)
   if (s,g)!=(-1,4.5):
    for o in pieces:b.data.objects.remove(o,do_unlink=True)
b.ops.wm.save_as_mainfile(filepath=b.path.abspath('//../68-ecran/Cyclope-Ecran.blend'))
