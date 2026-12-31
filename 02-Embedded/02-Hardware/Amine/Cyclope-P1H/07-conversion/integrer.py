"""Reprojette une partie du témoin P1E dans une copie de travail en mm."""
import bpy,sys,csv,math
from pathlib import Path
from mathutils import Vector
src=Path(bpy.data.filepath)
assert src.name in ('Integration.blend','Cyclope-P1.blend')
assert abs(bpy.context.scene.unit_settings.scale_length-.001)<1e-8
def bounds(obj):
 pts=[obj.matrix_world@Vector(p) for p in obj.bound_box]
 return [(round(min(p[i] for p in pts),4),round(max(p[i] for p in pts),4)) for i in range(3)]
def gap(a,b):
 d=[max(l-y,x-r) for (l,r),(x,y) in zip(a,b)]
 return round(math.sqrt(sum(max(0,v)**2 for v in d)) if max(d)>=0 else max(d),4)
others={o.name:bounds(o) for o in bpy.context.scene.objects if o.type in ('MESH','CURVE') and o.name not in ('U3','L1','Carte')}
for n in ('U3','L1'):
 ob=bpy.data.objects[n];ob.hide_render=True;ob.hide_set(True)
group=bpy.data.collections.new('P1E · conversion projetée')
bpy.context.scene.collection.children.link(group)
types={'U3':(2.1,3.1,1.),'L1':(2.,1.6,1.)}
for n in (5,6,9,10,11):types['C'+str(n)]=(2.2,1.45,1.45)
for n in ('C7','C8','R9','R10','R11'):types[n]=(1.1,.6,.65)
def material(name,color):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1)
 return m
mats={key:material(key,c) for key,c in dict(U=(.018,.09,.19),L=(.15,.22,.35),C=(.86,.51,.19),R=(.13,.37,.31)).items()}
placed={}
with open('../../Cyclope-P1E/Dossier/Implantation.csv') as f:
 for n,val,face,x,z,ang,_ in list(csv.reader(f,delimiter=';'))[1:]:
  if n not in types:continue
  w,h,y=types[n]
  if float(ang)%180:w,h=h,w
  y+=.1
  centre=3.3-y/2 if face=='F.Cu' else 4.3+y/2
  bpy.ops.mesh.primitive_cube_add(size=1,location=(float(x),centre,float(z)))
  o=bpy.context.object;o.name='P1E '+n;o.dimensions=(w,y,h)
  for col in list(o.users_collection):col.objects.unlink(o)
  group.objects.link(o);o.data.materials.append(mats[n[0]])
  bpy.context.view_layer.update()
  placed[n]=bounds(o)
assert set(placed)==set(types)
rows=[]
for n,box in placed.items():
 for name,f in {**others,**placed}.items():
  if name==n:continue
  if name in placed and name<n:continue
  dist=gap(box,f)
  if dist<1 or name in ('Diffuseur','Retour aluminium','LP112442 nominal','U4 antenne','Flanc.001'):
   rows.append([n,name,dist])
with open(src.stem+'-jeux.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['P1E','voisin','jeu_mm']);w.writerows(sorted(rows,key=lambda a:a[-1]))
if src.name=='Integration.blend':
 target=Path.cwd()/'Conversion.blend'
 assert target.resolve()!=src.resolve()
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(target),copy=True,compress=True)
