"""Ajouter les volumes H74 à un gabarit régénéré en mémoire depuis H72."""
from pathlib import Path
src=Path('../72-wroom/gabarit.py').read_text()
assert src.count('bpy.ops.wm.save_as_mainfile')==1
src=src.split('bpy.ops.wm.save_as_mainfile')[0].replace("open('appuis_usb.csv')","open('../72-wroom/appuis_usb.csv')")
exec(compile(src,'gabarit H72','exec'))
for n in ('Diffuseur RFQ','Retour aluminium RFQ','Pad RFQ'):
 bpy.data.objects.remove(bpy.data.objects[n],do_unlink=True)
parts=[('Aluminium 0.30',[21,46,-1.3,-1,-11,2],grey),
 ('Retour vers paroi',[45.7,46,-7.7,-1.3,-11,2],grey),
 ('Pâte côté plaque',[21,36,-1,-.95,-10.5,2],blue),
 ('Cale isolante',[21,36,-.95,.05,-10.5,2],gold),
 ('Pâte côté module',[21,36,.05,.1,-10.5,2],blue)]
for r in csv.DictReader(open('../01-faisabilite/Integration.csv'),delimiter=';'):
 if r['Objet'].startswith('Pince'):
  b=[float(r[k]) for k in ('Xmin','Xmax','Ymin','Ymax','Zmin','Zmax')]
  b[2]+=.3;b[3]+=.3
  parts.append((r['Objet'],b,green))
for n,b,c in parts:block(n,b,c)
bpy.context.view_layer.update()
from mathutils import Vector
import math
def bounds(n):
 o=bpy.data.objects[n]
 p=[o.matrix_world@Vector(v) for v in o.bound_box]
 return [fn(q[i] for q in p) for i in range(3) for fn in (min,max)]
def gap(a,b):
 ds=[max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4)]
 return math.hypot(*[max(g,0) for g in ds]) if max(ds)>=0 else max(ds)
def volume(n):
 b=bounds(n)
 return math.prod(b[i+1]-b[i] for i in (0,2,4))
assert abs(sum(volume(n) for n,b,c in parts[:2])-122.46)<.001
assert abs(sum(volume(n) for n,b,c in parts[2:5])-206.25)<.001
with open('jeux.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Objet','Voisin','Distance_mm'])
 for i,(n,b,c) in enumerate(parts):
  for m in ['U4 antenne RFQ','U4 blindage RFQ','Poche 15 pour cent','Protection pack','PCB unique','J1 position RFQ décalée']+[r[0] for r in parts[:i]]:
   g=gap(bounds(n),bounds(m))
   assert g>-.0001,(n,m,g)
   w.writerow([n,m,round(g,4)])
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(Path('X55-M50.blend').resolve()),compress=True)
