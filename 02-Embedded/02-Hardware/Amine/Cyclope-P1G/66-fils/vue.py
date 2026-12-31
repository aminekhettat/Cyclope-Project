"""Vue de contrôle depuis le côté positif Y, coque et supports masqués."""
import bpy as b
from mathutils import Vector
from pathlib import Path
s=b.context.scene
for o in s.objects:
 if o.type!='MESH':continue
 o.hide_render=not o.name.startswith(('F7 ','T66 ','Paire ','PCB •','Séparation','Volume cellule','P54 ','P63 '))
 if o.name.startswith('Paire '):
  o.color=(.96,.28,.05,1) if int(o.name[-1])<2 else (.10,.72,1.,1)
 elif o.name.startswith('T66 '):o.color=(.05,.48,.42,1)
 elif o.name=='F7 Carte':o.color=(.03,.22,.21,1)
 elif o.name.startswith('F7 U'):o.color=(.055,.065,.09,1)
 elif o.name.startswith('F7 J'):o.color=(.92,.60,.21,1)
 elif o.name.startswith('F7 '):o.color=(.42,.51,.53,1)
 else:o.color=(.65,.71,.76,1)
cam=s.camera;cam.data.type='ORTHO';cam.data.ortho_scale=103
cam.location=(82,146,69);cam.rotation_euler=(Vector((52,0,-1))-cam.location).to_track_quat('-Z','Y').to_euler()
s.render.engine='BLENDER_WORKBENCH'
s.display.shading.color_type='OBJECT';s.display.shading.light='STUDIO'
s.display.shading.show_cavity=True;s.display.shading.cavity_type='BOTH'
s.render.resolution_percentage=100;s.render.resolution_x=1440;s.render.resolution_y=630
s.render.filepath=str(Path('integration.png').resolve());s.render.image_settings.file_format='PNG'
b.ops.render.render(write_still=True)
