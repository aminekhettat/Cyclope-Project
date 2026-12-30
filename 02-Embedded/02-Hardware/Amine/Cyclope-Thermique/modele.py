import bpy as b, math,csv,os
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC';s.unit_settings.scale_length=.001
mats={}
for k,c in dict(shell=(.032,.065,.105),metal=(.38,.49,.59),board=(.008,.22,.16),gold=(.98,.44,.05),glass=(.01,.12,.28),cell=(.26,.34,.42),ink=(.011,.016,.027),aqua=(.02,.72,.69)).items():
 m=b.data.materials.new(k);m.use_nodes=True;m.diffuse_color=(*c,1);p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=.65 if k in ['gold','metal','cell'] else .1;mats[k]=m
parts=[]
def piece(name,pos,d,k,mass=0,r=.25,cyl=False,move=(0,0,0)):
 if cyl:b.ops.mesh.primitive_cylinder_add(vertices=64,radius=d[1]/2,depth=d[0],rotation=(0,math.pi/2,0),location=pos)
 else:b.ops.mesh.primitive_cube_add(size=1,location=pos)
 o=b.context.object;o.name=name
 if not cyl:o.dimensions=d
 b.ops.object.transform_apply(location=False,rotation=True,scale=True)
 o.data.materials.append(mats[k])
 if r:
  q=o.modifiers.new('Rayon','BEVEL');q.width=r;q.segments=4
 if mass:parts.append([name,mass,*pos]);o['masse_g']=mass
 if any(move):
  o.keyframe_insert(data_path='location',frame=1);o.location+=Vector(move);o.keyframe_insert(data_path='location',frame=40);o.location=pos
 return o
def cut(o,pos,d,cyl=False):
 tool=piece('outil',pos,d,'ink',0,0,cyl)
 b.context.view_layer.objects.active=o
 q=o.modifiers.new('Ouverture','BOOLEAN');q.operation='DIFFERENCE';q.object=tool
 b.ops.object.modifier_apply(modifier=q.name);b.data.objects.remove(tool,do_unlink=True)
out=(0,-29,-10);back=(0,25,11);plate=(0,-15,-5)
for sign,move in [(-1,out),(1,back)]:
 o=piece('Coque externe' if sign<0 else 'Coque branche',(48,4*sign,0),(96,8,26),'shell',4.55,1.5,move=move)
 b.context.view_layer.objects.active=o;b.ops.object.modifier_apply(modifier='Rayon')
 cut(o,(48,2*sign,0),(94,10,24));cut(o,(0,0,0),(5,9,9),True)
 if sign>0:cut(o,(39,3.2,-12),(10,4.2,4));cut(o,(40,3,12),(5,4,4))
piece('CAM1 capteur',(8,0,0),(2,12,16),'board',1)
piece('Optique',(3.5,0,0),(7,8,8),'ink',1,.3,True)
piece('Bague',(0.55,0,0),(.6,8.3,8.3),'aqua',0,.1,True)
piece('Verre',(0,0,0),(.2,6,6),'glass',0,.07,True)
piece('FR4 1 mm',(28,1,0),(35,1,22),'board',1.55)
piece('U4 ESP32 S3',(23,-1.1,0),(25.5,3.2,18),'board',3)
piece('Blindage',(26,-2.85,0),(18,.3,17),'metal')
for i in range(7):piece('Antenne indicative',(11+i*.78,-2.8,0),(.35,.15,9),'gold',0,.05)
piece('Interface isolante',(27,-4.65,0),(15,3.3,13),'aqua',.85)
piece('Aluminium 0.5 mm',(50,-6.55,0),(64,.5,20),'metal',1.728,.18,move=plate)
piece('J2 FPC',(15,2.6,0),(5,2.2,16),'ink',.35)
piece('J1 USB C',(39,3.2,-8.5),(9,3.4,8),'metal',.75)
piece('Port',(39,3.2,-12.56),(7,2,.15),'ink')
piece('SW1',(40,3,10),(4,3,4),'gold',.15)
for n,x,z,w in [('U1',24,5,5),('U2',31,5,3),('U3',24,-4,3),('L1',28,-4,2),('U5',31,-6,2),('U6',31,-2,2)]:
 piece(n,(x,2.5,z),(w,2,w),'ink',.07)
for j in range(2):
 for i in range(9):piece('Passifs',(38+j*4,-.1,i*2-8),(2,1.2,1),'gold',.02,.12)
piece('BAT1 hypothese 1200 mAh',(70,0,0),(46,10,22),'cell',22,1.2)
for x in [49,91]:piece('Ruban',(x,-5.1,0),(3,.2,21),'gold')
piece('Reserve assemblage AUX et nappe',(46,0,0),(.8,8,17),'ink',1.5)
def cg(a):
 m=sum(p[1] for p in a);return [m]+[sum(p[1]*p[i] for p in a)/m for i in range(2,5)]
x=round(cg(parts)[1],1)
piece('Clip semelle',(x,9,0),(20,2,11),'aqua',.8,.8,move=back)
piece('Clip retour',(x,12,4.5),(20,4,2),'shell',.5,move=back)
piece('Clip lame',(x,15,0),(20,2,11),'shell',.7,.8,move=back)
with open('masses.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['piece','g','x_mm','y_mm','z_mm']);w.writerows(parts)
 for mass in (17,22,27):
  a=[[n,mass if n.startswith('BAT1') else m,*pos] for n,m,*pos in parts];v=cg(a);print('BILAN',mass,x,v);w.writerow(['Total BAT '+str(mass),*v])
s.frame_end=40;s.frame_set(40)
s.world=b.data.worlds.new('Studio');s.world.color=(.5,.57,.67)
def aim(o):o.rotation_euler=(Vector((48,0,0))-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power in [((-20,-70,110),240000),((110,30,80),180000),((45,-110,-25),95000)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=power;o.data.size=80;aim(o)
b.ops.object.camera_add(location=(-45,-160,108));o=b.context.object;aim(o);s.camera=o;o.data.type='ORTHO';o.data.ortho_scale=144
s.render.engine='CYCLES';s.cycles.samples=6;s.render.resolution_x=1100;s.render.resolution_y=850;s.render.resolution_percentage=100
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.shading.color_type='MATERIAL'
b.ops.object.select_all(action='DESELECT')
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Cyclope.blend'))
for frame in (40,1):
 s.frame_set(frame);s.render.filepath=os.path.abspath('vue%d.png'%frame);b.ops.render.render(write_still=True)
