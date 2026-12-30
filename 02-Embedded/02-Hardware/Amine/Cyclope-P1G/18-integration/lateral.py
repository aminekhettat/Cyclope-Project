import bpy as b,csv
from mathutils import Vector
from pathlib import Path
s=b.context.scene;cam=s.camera
b.context.preferences.filepaths.save_version=0
col=b.data.collections.new('06 • Verrou sur flanc intérieur')
s.collection.children.link(col)
def cube(label,p,d,c):
 b.ops.mesh.primitive_cube_add(size=1,location=p)
 o=b.context.object
 for group in list(o.users_collection):group.objects.unlink(o)
 col.objects.link(o);o.name='F7 '+label;o.dimensions=d
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 m=b.data.materials.get(c) or b.data.materials.new(c)
 m.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(c)]+[1];o.data.materials.append(m)
cube('Carte',(75.5,5.55,-1.4),(41,.8,20),'1C8078')
for r in csv.DictReader(open('positions.csv'),delimiter=';'):
 x,z,dx,dz,h=[float(r[k]) for k in ('x','z','dx','dz','h')]
 assert 55<x-dx/2 and x+dx/2<96 and -11.4<z-dz/2 and z+dz/2<8.6
 cube(r['ref'],(x,5.95+h/2,z),(dx,h,dz),'E1AA50' if r['ref']=='J1' else '212932' if r['ref'][0]=='U' else 'C1BCAD')
b.context.view_layer.update()
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Lateral.blend').resolve()),copy=True)
for o in s.objects:
 if o.name in ('Corps creux','Couvercle','Plan de collage périphérique') or o.name.startswith(('Patin','Pont','Lame','Relief')):o.hide_render=True
cam.data.ortho_scale=65
cam.location=(121,140,68);cam.rotation_euler=(Vector((73,0,1))-cam.location).to_track_quat('-Z','Y').to_euler()
s.render.filepath=str(Path('lateral.png').resolve());b.ops.render.render(write_still=True)
