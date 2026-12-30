"""Utiliser uniquement les éléments communs de la maquette USB."""
from pathlib import Path
src=Path('../07-usb/modele.py').read_text()
s=src[:src.index("sub(body,contour('Ouverture membrane'")].replace("open('","open('../07-usb/").replace("('SW1',1.9),('SW2',1.9),('SW3',1.9),",'')
s=s.replace('(75.9,0,0)','(75.9,0,-1.6)').replace('(55.3,0,0)','(55.3,0,-1.6)').replace("cube('Séparation isolante'","sep=cube('Séparation isolante'")
exec(s)
exec(src[src.index("disk('Vitre avant'"):src.index("contour('Membrane continue'")])
lot('03b • Platine de commande')
with open('positions.csv') as f:comps=list(csv.DictReader(f,delimiter=';'))
cube('Carte de commande',(72,0,12.4),(34,8,1),'147368',.03)
for w in comps:
 x,y,h=[float(w[j]) for j in ('x','y','hauteur')]
 n=w['ref']
 if n.startswith('SW'):
  cube(n,(x,y,13.55),(4.6,2.8,1.3),'758591',.15)
  disk('Contact '+n,(x,y,14.5),1.7,.6,'283237','Z')
  sub(body,disk('outil',(x,0,15.2),4.6,3,navy,'Z'))
  index=int(n[-1])
  disk('Tige '+n,(x,0,15.33),2,0.74,'1A786E','Z')
  disk({1:'Marche',2:'Menu',3:'Sélection'}[index],(x,0,16.58),5.5,.7,'164C52','Z')
  for t in range(4-index):disk('Repère '+n,(x+(t-(3-index)/2)*1.25,0,17.1),.85,.38,'B6F1DA','Z')
 elif n!='J1':
  cube(n,(x,y,12.9+h/2),(1,.58,h),'252E34',.05)
cube('Membrane supérieure',(73.5,0,15.975),(29,8,.55),accent,.16)
for k0 in [-1,1]:
 cube('Longeron porteur',(72,k0*5.2,11.2),(34,5.2,1.4),navy,.1)
 cube('Guide de platine',(72,k0*4.65,12.6),(34,1,1.6),navy,.1)
sub(sep,cube('outil',(52.9,0,13.1),(2,7.8,2.0),navy,.22))
cube('Liaison souple • réservation',(49,0,13.0),(17,6.6,.2),'B76B2B',.06)
exec(src[src.index("cube('Bouchon USB"):src.index('b.ops.wm.save_as_mainfile')])
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Commandes.blend').resolve()),copy=True)
vue((-12,-135,143),'dessus')
for o in s.objects:
 if o.name in ('Corps creux','Couvercle','Plan de collage périphérique') or o.name.startswith(('Patin','Pont','Lame','Relief')):o.hide_render=True
cam.data.ortho_scale=67
cam.location=(29,-85,63);cam.rotation_euler=(Vector((68,0,4))-cam.location).to_track_quat('-Z','Y').to_euler()
s.render.filepath=str(Path('platine.png').resolve());b.ops.render.render(write_still=True)
