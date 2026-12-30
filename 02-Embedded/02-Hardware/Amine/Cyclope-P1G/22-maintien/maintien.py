from pathlib import Path
src=Path('../18-integration/lateral.py').read_text()
exec(src[:src.index("cube('Carte'")])
# La coque est ouverte depuis la face négative Y, chaque appui est solidaire de la paroi positive.
for sign in (-1,1):
 z=-1.4+sign*9.70
 cube('Portée '+str(sign),(75.5,6.95,z),(39,1.7,.60),'2C6570')
 cube('Adhésif '+str(sign),(75.5,6.025,z),(39,.15,.60),'E8BC59')
 cube('Butée '+str(sign),(75.5,6.6,-1.4+sign*10.6),(39,2.4,.8),'2C6570')
b.context.view_layer.update()
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Maintien.blend').resolve()),copy=True)
for o in s.objects:
 if o.name in ('Corps creux','Couvercle','Plan de collage périphérique') or o.name.startswith(('Patin','Pont','Lame','Relief')):o.hide_render=True
cam.data.ortho_scale=56
cam.location=(114,145,60);cam.rotation_euler=(Vector((75,0,0))-cam.location).to_track_quat('-Z','Y').to_euler()
s.render.filepath=str(Path('maintien.png').resolve());b.ops.render.render(write_still=True)
