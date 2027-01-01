"""Translation commune du berceau et de la baie. Gabarit de service séparé."""
import bpy,math,csv
from mathutils import Vector
from pathlib import Path
src=Path(bpy.data.filepath).stem
assert src in ('Integration','Cyclope-P1','Acces')
sc=bpy.context.scene
def box(o):
 p=[o.matrix_world@Vector(v) for v in o.bound_box]
 return [fn(q[i] for q in p) for i in range(3) for fn in (min,max)]
def gap(a,b):
 d=[max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4)]
 return math.hypot(*(max(x,0) for x in d)) if max(d)>=0 else max(d)
def shift(o,d):
 m=o.matrix_world.copy()
 m.translation+=Vector(d);o.matrix_world=m
dz=-2.25
if src=='Acces':sc.objects['J2 hypothèse'].name='J2'
before={o.name:box(o) for o in sc.objects if o.type=='MESH'}
for n,b in before.items():
 o=sc.objects[n]
 if n.startswith('CAM1') or n.startswith('Cadre') or n=='J2 RFQ':shift(o,(0,0,dz))
 elif src!='Acces' and n=='J2':shift(o,(0,0,dz))
 elif src=='Acces' and n=='J2':shift(o,(1,0,-.2))
 elif n in ('Face','Face.001'):
  assert src!='Acces'
  o.data=o.data.copy()
  for v in o.data.vertices:
   point=o.matrix_world@v.co
   if abs(abs(point.z)-4.5)<.001:
    point.z+=dz;v.co=o.matrix_world.inverted()@point
  o.data.update()
bpy.context.view_layer.update()
env={n:box(sc.objects[n]) for n in before}
def center(n):return sum(env[n][4:])/2
for n in ('CAM1 contacts','CAM1 verre','J2'):assert abs(center(n)-dz)<1e-4,(n,center(n))
assert abs(sum(env['J2'][:2])/2-14)<1e-4
if src!='Acces':
 assert abs(env['Face'][5]-dz+4.5)<1e-4 and abs(env['Face.001'][4]-dz-4.5)<1e-4
 assert abs(env['Face'][4]+13.5)<1e-4 and abs(env['Face.001'][5]-13.5)<1e-4
 assert all(before[n]==env[n] for n in ('Carte','U4 antenne','LP112442 nominal' if src=='Integration' else 'Pack 1S'))
else:
 env['Levier']=[10,15,6.3,10,dz-6,dz+6]
with open(src+'.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['mobile','obstacle','jeu_mm'])
 for n in ['CAM1 contacts','CAM1 acier','CAM1 support','J2']+(['Levier'] if src=='Acces' else []):
  for k,b in env.items():
   if k==n or (k!='Levier' and sc.objects[k].display_type=='WIRE'):continue
   if k.startswith('CAM1') and n.startswith('CAM1'):continue
   w.writerow([n,k,round(gap(env[n],b),4)])
if src=='Integration':
 bpy.ops.wm.save_as_mainfile(filepath=str(Path('Axe.blend').resolve()),copy=True,compress=True)
