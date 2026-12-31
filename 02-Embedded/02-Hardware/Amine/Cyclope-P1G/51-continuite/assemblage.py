"""Ouvrir le témoin Blender du lot 24 avant d'exécuter ce script."""
from pathlib import Path
import bpy as b,csv,itertools
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=b.context.scene
b.context.preferences.filepaths.save_version=0
for ref in ('U1','U2','U3','L1'):b.data.objects.remove(b.data.objects[ref],do_unlink=True)
col=b.data.collections.new('07 • Carte principale 51')
s.collection.children.link(col)
parts={}
for r in csv.DictReader(open('corps.csv'),delimiter=';'):
 ref=r['ref'];p=Vector([float(r[k]) for k in ('X','Y','Z')]);d=Vector([float(r[k]) for k in ('dx','dy','dz')])
 if ref in ('J1','J2','J3','U4'):
  o=b.data.objects[ref if ref!='U4' else 'U4 • blindage']
  if ref=='J3':o.location=p
  assert (p-o.location).length<.01 and (d-o.dimensions).length<.01,(ref,p,o.location,d,o.dimensions)
 else:
  mesh=b.data.meshes.new('P51 '+ref)
  vs=[(i*d.x/2,j*d.y/2,k*d.z/2) for i,j,k in itertools.product((-1,1),repeat=3)]
  mesh.from_pydata(vs,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
  mesh.update()
  o=b.data.objects.new('P51 '+ref,mesh);col.objects.link(o);o.location=p
  color={'C':'A6815D','R':'353B40','J':'E1AA50','T':'E1AA50','D':'225868'}.get(ref[0],'1B2531')
  mat=b.data.materials.get(color) or b.data.materials.new(color)
  mat.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(color)]+[1];mesh.materials.append(mat)
 parts[ref]=o
 o['reference_pcb']=ref;o['modele']=r['origine']
assert len(parts)==155
b.context.view_layer.update()
objs={o.name:o for o in s.objects if o.type=='MESH'}
dg=b.context.evaluated_depsgraph_get()
def make(o):
 ob=o.evaluated_get(dg);mesh=ob.to_mesh()
 pts=[ob.matrix_world@v.co for v in mesh.vertices]
 tree=BVHTree.FromPolygons(pts,[list(p.vertices) for p in mesh.polygons],epsilon=.00001)
 ob.to_mesh_clear()
 return pts,tree
geometry={name:make(o) for name,o in objs.items()}
with open('contacts.csv','w') as f,open('voisins.csv','w') as g:
 w=csv.writer(f,delimiter=';');w.writerow(['ref','objet','paires_faces'])
 v=csv.writer(g,delimiter=';');v.writerow(['objet','distance_sommet_surface_mm'])
 seen=set()
 for ref,o in parts.items():
  pts,t=geometry[o.name]
  for name,(other,u) in geometry.items():
   if name==o.name or name=='PCB • contour KiCad':continue
   if ref=='J3':
    ds=[u.find_nearest(p)[3] for p in pts]+[t.find_nearest(p)[3] for p in other]
    v.writerow([name,round(min(ds),5)])
   key=tuple(sorted((name,o.name)))
   if key in seen:continue
   seen.add(key)
   q=len(t.overlap(u))
   if q:w.writerow([ref,name,q])
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Continuite.blend').resolve()),copy=True)
