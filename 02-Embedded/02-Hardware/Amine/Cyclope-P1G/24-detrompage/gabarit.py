import bpy as b,csv,bmesh
from mathutils import Vector
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC';s.unit_settings.scale_length=.001
b.context.preferences.filepaths.save_version=0
def mat(o,color):
 m=b.data.materials.get(color) or b.data.materials.new(color)
 m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(color)]+[1];o.data.materials.append(m)
 return o
def cube(n,p,d,color):
 b.ops.mesh.primitive_cube_add(size=1,location=p);o=b.context.object;o.name=tag+' '+n;o.dimensions=d
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 return mat(o,color)
def cyl(n,x,y,z,d,h):
 b.ops.mesh.primitive_cylinder_add(vertices=64,radius=d/2,depth=h,location=(x,y,z))
 o=b.context.object;o.name=tag+' '+n
 return mat(o,'C1CDD1')
def lire(n):return list(csv.DictReader(open(n+'.csv'),delimiter=';'))
for tag,dx,half,thick,edge in [('T',-9,4,1,7.5),('V',9,10,.8,7.5)]:
 # Surface du circuit à zéro, plan de référence du porte-fils à -0,70.
 cube('Socle',(dx-5,0,-1.7),(10,2*edge+1.4,2),'223542')
 cube('Assise',(dx+2.75,0,(-2.7-thick)/2),(5.5,2*half,2.7-thick),'223542')
 cube('Extrait PCB',(dx+2.75,0,-thick/2),(5.5,2*half,thick),'087865')
 cube('Butée arrière',(dx-8.85,0,-.4),(.5,14.9,.60),'435160')
 strip=cube('Peigne',(dx-4.5,0,-.4),(8,2*edge-.1,.6),'E5B054')
 for r in lire('pions'):
  if r['carte']!=tag:continue
  x,y=dx+float(r['x']),float(r['y'])
  tool=cyl('outil',x,y,-.4,1.14,3)
  m=strip.modifiers.new('Alésage','BOOLEAN');m.operation='DIFFERENCE';m.object=tool
  b.context.view_layer.objects.active=strip;b.ops.object.modifier_apply(modifier=m.name)
  b.data.objects.remove(tool,do_unlink=True)
  cyl('Pion',x,y,.05,1,1.5)
 for r in lire('plages'):
  if r['carte']!=tag:continue
  x,y=float(r['x']),float(r['y'])
  cube('Plage '+r['net'],(dx+x,y,.018),(1.6,.72,.036),'DA8B36')
  cube('Support fil '+r['broche'],(dx-4.5,y,-.032),(8,.42,.136),'E5B054')
  for cote in (-1,1):cube('Guide fil',(dx-4.5,y+cote*.23,.111),(8,.14,.15),'CF983F')
  cube('Fil '+r['broche'],(dx+(x-9)/2,y,.116),(x+9,.24,.16),'E4E9E8' if r['broche']!='1' else 'D54930')
 for xx in (-6.2,-2.2):cube("Bride",(dx+xx,0,.346),(.85,6.4 if tag=="T" else 10.8,.30),"6D848A")
 for sign in (-1,1):
  cube('Guide cassette',(dx-4.5,sign*7.85,-.35),(8,.6,.7),'435160')
  cube('Butée chant',(dx-.25,sign*(half-.35),-.4),(.5,.6,.6),'435160')
  cube('Rive',(dx+2.75,sign*(half+.36),-1.6),(5.5,.6,2.2),'435160')
 b.ops.object.text_add(location=(dx-8,-edge-3.1,0));o=b.context.object
 o.data.body='T  /  TOUCHES' if tag=='T' else 'V  /  VERROU'
 o.data.size=1.1;o.data.extrude=.02;mat(o,'182F3B')
for o in s.objects:
 if o.type=='MESH':
  mesh=bmesh.new();mesh.from_mesh(o.data);assert all(e.is_manifold for e in mesh.edges),o.name;mesh.free()
b.ops.object.camera_add(location=(11,-35,68));cam=b.context.object;s.camera=cam
cam.rotation_euler=(Vector((-2,-1.7,0))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO';cam.data.ortho_scale=44
s.render.engine='BLENDER_WORKBENCH';s.display.shading.color_type='MATERIAL';s.display.shading.show_cavity=True
s.display.shading.light='STUDIO';s.world=b.data.worlds.new('Studio');s.world.color=(.8,.85,.85)
s.render.resolution_x=1400;s.render.resolution_y=1000
b.ops.wm.save_as_mainfile(filepath=str(Path('Gabarit.blend').resolve()),copy=True)
s.render.filepath=str(Path('gabarit.png').resolve());b.ops.render.render(write_still=True)
