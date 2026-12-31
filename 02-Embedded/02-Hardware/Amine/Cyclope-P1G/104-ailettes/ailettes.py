"""Ajouter des nervures externes sans découpe de la paroi sur deux variantes."""
import bpy as b, csv
from mathutils.bvhtree import BVHTree
b.context.preferences.filepaths.save_version=0
def tree(o):
 return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[list(f.vertices) for f in o.data.polygons])
base={o.name:tree(o) for o in b.context.scene.objects if o.type=='MESH' and not o.hide_get() and not o.name.startswith(('Patin ','Lame ','Pont '))}
with open('geometrie.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('signe paroi nervures largeur_mm profondeur_mm hauteur_mm pas_mm ajout_surface_mm2 volume_mm3'.split())
 for sign,wall in [(1,'Corps creux'),(-1,'Couvercle')]:
  assert wall in base
  for label,side in [("A",1),("B",-1)]:
   col=next(c for c in b.data.collections if c.name.endswith("Fixation alternative "+label))
   col.hide_viewport=col.hide_render=(side==sign)
  b.context.view_layer.update()
  parts=[]
  for i in range(12):
   b.ops.mesh.primitive_cube_add(size=1,location=(5+i*4,sign*10.45,-1))
   o=b.context.object;o.name=f'104 Nervure {i+1:02}'
   o.dimensions=(1.2,3.1,22);o.color=(.10,.54,.51,1)
   b.ops.object.transform_apply(location=False,rotation=False,scale=True)
   bevel=o.modifiers.new('Rayon de bord','BEVEL');bevel.width=.28;bevel.segments=4
   b.ops.object.modifier_apply(modifier=bevel.name)
   b.context.view_layer.update()
   t=tree(o)
   assert [n for n,mesh in base.items() if mesh.overlap(t)]==[wall],o.name
   assert not any(tree(p).overlap(t) for p in parts)
   parts.append(o)
  # Surface exposée et volume hors paroi après découpe du maillage à Y = ±9
  import bmesh
  area=vol=0
  for o in parts:
   m=bmesh.new();m.from_mesh(o.data);m.transform(o.matrix_world)
   bmesh.ops.bisect_plane(m,geom=list(m.verts)+list(m.edges)+list(m.faces),plane_co=(0,9*sign,0),plane_no=(0,sign,0),clear_inner=True)
   ext=sum(t.calc_area() for t in m.faces)
   caps=bmesh.ops.holes_fill(m,edges=[e for e in m.edges if e.is_boundary])['faces']
   assert caps and all(e.is_manifold for e in m.edges)
   area+=ext-sum(c.calc_area() for c in caps)
   bmesh.ops.recalc_face_normals(m,faces=list(m.faces))
   vol+=m.calc_volume();m.free()
  w.writerow([sign,wall,12,1.2,3,22,4,round(area,3),round(vol,3)])
  b.ops.wm.save_as_mainfile(filepath=b.path.abspath('//')+'../104-ailettes/Nervures'+('A' if sign==1 else 'B')+'.blend',copy=True)
  for o in parts:b.data.objects.remove(o,do_unlink=True)
