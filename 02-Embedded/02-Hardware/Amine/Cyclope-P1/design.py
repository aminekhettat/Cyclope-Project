import bpy as b, math, csv, os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.unit_settings.system='METRIC'
s.unit_settings.scale_length=.001
s.unit_settings.length_unit='MILLIMETERS'
rows=[]
def part(name,p,d,g,c='263747',cyl=False):
 if cyl:b.ops.mesh.primitive_cylinder_add(vertices=64,radius=d[1]/2,depth=d[0],rotation=(0,math.pi/2,0),location=p)
 else:b.ops.mesh.primitive_cube_add(size=1,location=p)
 o=b.context.object;o.name=name
 if not cyl:o.dimensions=d
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 m=o.modifiers.new('Rayon','BEVEL');m.width=min(.65,min(d)*.14);m.segments=4
 a=b.data.materials.get(c) or b.data.materials.new(c)
 a.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(c)]+[1];o.data.materials.append(a)
 o['grammes']=g;rows.append([name,g,*p,*d])
 return o
part('CAM1 acier',(5.15,0,0),(.2,8,8),.10,'B2BCC7')
part('CAM1 support',(3.95,0,0),(2.2,8,8),.23)
part('CAM1 M7',(1.925,0,0),(1.85,7,7),.26,'112432',True)
part('CAM1 verre',(1,0,0),(.16,4,4),.12,'268DA4',True)
# pli 90 degrés, rayon 2
for i in range(18):
 t=(i+.5)*math.pi/36
 o=part('CAM1 courbe '+str(i),(7.2-2*math.cos(t),4+2*math.sin(t),0),(.12,.18,6),.002,'CE832D');o.rotation_euler.z=-t
end=7.2+13-math.pi
part('CAM1 flex',((7.2+end-4.5)/2,6,0),(end-4.5-7.2,.12,6),.054,'CE832D')
part('CAM1 contacts',(end-2.25,6,0),(4.5,.3,12.5),.1,'EFAD40')
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':a.spaces.active.region_3d.view_distance=30;a.spaces.active.region_3d.view_location=(8,2,0);a.spaces.active.shading.color_type='MATERIAL'
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Camera.blend'),copy=True)
part('J2',(14,5.1,0),(5,1.6,15),.35,'E0DDD4')
part('Carte',(30,3.8,-2.5),(42,1,19),1.55,'08766A')
part('U4 blindage',(28,1.7,-2.75),(18,3.2,19),2.75,'ADB8BC')
part('U4 antenne',(28,2.9,10),(18,.8,6.5),.25,'123133')
part('Pad',(28,-.45,-3),(16,1.1,15),.85,'57B4B8')
plate=part('Diffuseur',(34,-1.25,-3),(32,.5,16),.6912,'B4C7D0')
part('Pack 1S',(75,0,0),(44,9,22),22,'96ADB8')
for n,x,z,w,h in [('U1',46,2,6,6),('U2',40,3,3,3),('U3',40,-3,3,3),('L1',44,-3,2,2),('U5',13,-6,3,3),('U6',13,0,3,3),('Traducteurs',13,4,5,4)]:
 part(n,(x,2.3,z),(w,2,h),.07 if n!='Traducteurs' else .2)
part('J1',(45,5.65,-10),(10,2.7,8),.75,'BACBD2')
part('SW1',(46,5.3,5),(5,2,4),.15)
b.ops.object.empty_add(location=(35,3,0));b.context.object.name='Réserve passifs et assemblage';b.context.object['grammes']=1.66
rows.append(['Passifs et marge assemblage',1.66,35,3,0,0,0,0])
shell=[]
for y in [-7.5,7.5]:shell.append(part('Flanc',(50,y,0),(100,1,29),3.1))
for z in [14]:shell.append(part('Chant',(50,0,z),(100,14,1),1.5))
for x,w in [(19.5,39),(75.5,49)]:
 part('Fond',(x,0,-14),(w,14,1),1.32*w/88)
part('Bord USB',(45,-2,-14),(12,10,1),.14)
retour=part('Retour aluminium',(49.75,-4.25,-3),(.5,5.5,16),.1188,'B4C7D0')
shell.append(part('Talon',(99.5,0,0),(1,14,27),.4))
for sign in [-1,1]:
 shell.append(part('Face',(0.5,0,sign*9),(1,14,9),.14))
 shell.append(part('Cadre',(0.5,sign*5.75,0),(1,2.5,9),.035))
x=sum(r[1]*r[2] for r in rows)/sum(r[1] for r in rows)
for y,z,d,g in [(9,0,(18,2,13),.8),(12,5,(18,4,2),.5),(15,0,(18,2,12),.7)]:part('Pince',(x,y,z),d,g,'174B56')
with open('masses.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('piece g x y z dx dy dz'.split());w.writerows(rows)
 for bat in [17,22,27]:
  m=sum(r[1] for r in rows)+bat-22
  w.writerow(['Total BAT '+str(bat),m,*[(sum(r[1]*r[j] for r in rows)+(bat-22)*[75,0,0][j-2])/m for j in (2,3,4)]])
b.ops.object.camera_add(location=(-18,-150,82))
cam=s.camera=b.context.object;cam.rotation_euler=(Vector((50,0,0))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=122
s.render.engine='BLENDER_WORKBENCH';s.display.shading.color_type='MATERIAL';s.display.shading.show_cavity=True
s.render.resolution_x=1200;s.render.resolution_y=600;s.render.resolution_percentage=100
s.world=b.data.worlds.new('Studio');s.world.color=(.7,.76,.8)
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.shading.color_type='MATERIAL'
for name,hidden in [('Ferme',[]),('Interieur',[shell[0],shell[2],plate,retour])]:
 for o in hidden:o.hide_render=True;o.hide_set(True)
 s.render.filepath=os.path.abspath(name+'.png')
 if hidden:b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Cyclope-P1.blend'))
 b.ops.render.render(write_still=True)
