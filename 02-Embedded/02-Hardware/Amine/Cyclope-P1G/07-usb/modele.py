"""Blender 5. Générer après verifier.py, unités internes en mm."""
import bpy as b,math,csv,bmesh,os
from mathutils import Vector
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC';s.unit_settings.scale_length=.001;s.unit_settings.length_unit='MILLIMETERS'
b.context.preferences.filepaths.save_version=0
def lot(label):
 global group
 group=b.data.collections.new(label);s.collection.children.link(group);return group
def paint(o,n,c):
 for col in list(o.users_collection):col.objects.unlink(o)
 group.objects.link(o);o.name=n
 m=b.data.materials.get(c) or b.data.materials.new(c)
 m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(c)]+[1];o.data.materials.append(m)
 return o
def apply(o,m):
 b.context.view_layer.objects.active=o;b.ops.object.modifier_apply(modifier=m.name)
def cube(n,p,d,c='23414B',radius=0):
 b.ops.mesh.primitive_cube_add(size=1,location=p);o=paint(b.context.object,n,c);o.dimensions=d
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if radius:
  m=o.modifiers.new('Congé','BEVEL');m.width=radius;m.segments=6;apply(o,m)
 return o
def disk(n,p,diam,length,c,axis='X'):
 rot={'X':(0,math.pi/2,0),'Y':(math.pi/2,0,0),'Z':(0,0,0)}[axis]
 b.ops.mesh.primitive_cylinder_add(vertices=64,depth=length,radius=diam/2,location=p,rotation=rot)
 return paint(b.context.object,n,c)
def sub(o,c):
 m=o.modifiers.new('Dégagement','BOOLEAN');m.operation='DIFFERENCE';m.object=c;m.solver='EXACT'
 apply(o,m);b.data.objects.remove(c,do_unlink=True)
def contour(n,y0,y1,shape,c):
 N=len(shape)
 pts=[(x,y,z) for y in [y0,y1] for x,z in shape]
 faces=[list(range(N)),list(reversed(range(N,2*N)))]+[(i,i+N,(i+1)%N+N,(i+1)%N) for i in range(N)]
 mesh=b.data.meshes.new(n);mesh.from_pydata(pts,[],faces);mesh.update()
 bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
 o=b.data.objects.new(n,mesh);group.objects.link(o);return paint(o,n,c)
def rounded(x,z,dx,dz,r):
 return [(x+sx*(dx/2-r)+r*math.cos(math.radians(j*90+t)),z+sz*(dz/2-r)+r*math.sin(math.radians(j*90+t))) for j,(sx,sz) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]) for t in range(0,91,10)]
with open('interfaces.csv') as f:parts={r['ref']:r for r in csv.DictReader(f,delimiter=';')}
with open('contour.csv') as f:pts=[(float(r['X_mm']),float(r['Z_mm'])) for r in csv.DictReader(f,delimiter=';')]
lot('01 • Électronique USB')
contour('PCB • contour KiCad',1.5,2.5,pts,'087665')
for ref,height in [('J1',3.2),('J2',1.9),('J3',8.5),('SW1',1.9),('SW2',1.9),('SW3',1.9),('U1',1),('U2',1),('U3',1),('L1',1.1)]:
 row=parts[ref];a,c,d,e=[float(row[k]) for k in ['xmin','xmax','zmin','zmax']]
 y=1.5-height/2 if row['face']=='F.Cu' else 2.5+height/2
 part=cube(ref,((a+c)/2,y,(d+e)/2),(c-a,height,e-d),'C9D3D7' if ref.startswith('J') else '252E34',.12)
 if ref=='J1':sub(part,cube('outil',(45,4.1,-11.2),(8.2,2.4,2),'202D35',.45))
cube('U4 • blindage',(28,-.1,-2.725),(18,3.2,19.45),'A9BDC8',.22)
cube('U4 • antenne',(28,1.1,10.05),(18,.8,6),'23526A',.15)
cube('Réserve pad thermique',(28,-2.25,-3.6),(14,1.1,12),'94C0B5',.2)
cube('Diffuseur à qualifier',(32,-3.1,-4),(24,.6,13),'98A8B1',.15)
lot('02 • Optique et pack témoins')
cube('Volume cellule 1S • enveloppe de travail',(75.9,0,0),(44,9,22),'8CA1AD',1.6)
cube('Isolation pack',(55.3,0,0),(2.8,9.1,21.5),'DC923D',.45)
cube('Séparation isolante',(52.9,0,0),(1,15.4,28.6),'345861',.35)
cube('CAM • support',(4,0,0),(2.2,8.5,8.5),'182631',.35)
disk('CAM • M7',(1.95,0,0),7,1.9,'0F2231')
disk('CAM • verre',(0.89,0,0),4,.2,'186B80')
# Le trajet de nappe reste un volume à réserver, sans modèle de pli certifié.
lot('03 • Corps, commandes et fenêtre')
navy='315567';accent='10AC9D'
outer=rounded(49,0,102,31.4,4)
body=contour('Corps creux',-7.5,9,outer,navy)
sub(body,contour('Intérieur',-9,7.8,rounded(49,0,99.6,29,2.8),navy))
sub(body,disk('Ouverture optique',(-1,0,0),14,5,navy))
sub(body,cube('Passage USB',(45,4.0,-15),(14.8,7.6,4),navy,.32))
sub(body,contour('Ouverture membrane',7,10,rounded(33,4.9,19.6,4.8,2),navy))
disk('Vitre avant',(-1.68,0,0),13.95,.55,'308EAA')
ring=disk('Couronne optique',(-2.16,0,0),15.3,.55,accent)
sub(ring,disk('trou',(-2,0,0),13.6,2,navy))
contour('Membrane continue',8.94,9.38,rounded(33,4.9,22,6.3,2.9),accent)
for j,x in enumerate([26,33,40]):
 disk('Poussoir flexible '+str(j),(x,6.775,4.9),2.3,4.35,'185D65','Y')
 disk(['Sélection','Menu','Marche'][j],(x,9.68,4.9),[3.5,4,4.6][j],.65,'0B4350','Y')
 for t in range(j+1):disk('Relief tactile',(x+(t-j/2)*1.12,10.11,4.9),.7,.32,'B6F1DA','Y')
cube('Bouchon USB • réserve',(45,4,-16.16),(16,8.8,.9),accent,.32)
cover=lot('04 • Couvercle de visite')
contour('Couvercle',-9,-7.8,outer,navy)
seal=contour('Plan de collage périphérique',-7.8,-7.5,rounded(49,0,101.7,31.1,3.85),accent)
sub(seal,contour('intérieur',-8,-7.3,rounded(49,0,99.9,29.3,2.95),navy))
for sign,side in [(1,'A'),(-1,'B')]:
 clamp=lot('05 • Fixation alternative '+side)
 for x in [57.5,70.5]:
  cube('Patin '+side,(x,sign*10,0),(7,2,14),'20566B',.65)
  cube('Pont '+side,(x,sign*12.65,6),(7,4.3,2),'20566B',.6)
  cube('Lame '+side,(x,sign*14.75,0),(7,1.8,13.7),accent,.65)
 if sign>0:clamp.hide_render=True;clamp.hide_viewport=True
# Contrôle de fermeture des maillages de chaque solide.
with open('solides.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['groupe','objet','mm3','aretes_non_manifold'])
 for obj in b.data.objects:
  if obj.type!='MESH':continue
  bm=bmesh.new();bm.from_mesh(obj.data);bad=sum(not e.is_manifold for e in bm.edges)
  vol=abs(bm.calc_volume());bm.free()
  w.writerow([obj.users_collection[0].name,obj.name,round(vol,3),bad])
  assert not bad and vol>.01,obj.name
lot('06 • Vues')
b.ops.object.camera_add(location=(-32,174,88))
cam=s.camera=b.context.object
def vue(pos,nom):
 cam.location=pos;cam.rotation_euler=(Vector((49,0,0))-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(Path(nom+'.png').resolve());b.ops.render.render(write_still=True)
cam.data.type='ORTHO';cam.data.ortho_scale=123
s.render.engine='BLENDER_WORKBENCH';s.display.shading.color_type='MATERIAL';s.display.shading.show_cavity=True
s.display.shading.cavity_type='BOTH';s.display.shading.light='STUDIO'
s.render.resolution_x=1450;s.render.resolution_y=775;s.render.resolution_percentage=100
s.render.film_transparent=True;s.render.use_stamp_filename=False
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  v=area.spaces.active;v.region_3d.view_distance=103;v.region_3d.view_location=(49,0,0);v.shading.color_type='MATERIAL'
cam.rotation_euler=(Vector((49,0,0))-cam.location).to_track_quat('-Z','Y').to_euler()
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-USB.blend').resolve()),copy=True)
cover.hide_render=True;clamp.hide_render=True
cover.hide_render=False;clamp.hide_render=False
cam.data.ortho_scale=38
cam.location=(61,23,-54);cam.rotation_euler=(Vector((45,3,-12))-cam.location).to_track_quat('-Z','Y').to_euler()
for o in s.objects:
 if o.name.startswith('Bouchon'):o.hide_render=True
s.render.filepath=str(Path('prise.png').resolve());b.ops.render.render(write_still=True)
