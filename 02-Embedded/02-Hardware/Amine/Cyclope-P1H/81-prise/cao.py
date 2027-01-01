"""Rejeu sur la maquette H78, coordonnées en mm."""
import bpy,csv
from pathlib import Path
from mathutils import Vector
assert Path(bpy.data.filepath).name=='Pack102540.blend'
sc=bpy.context.scene
def box(o):
 p=[o.matrix_world@Vector(a) for a in o.bound_box]
 return [round(f(v[i] for v in p),5) for i in range(3) for f in (min,max)]
env={o.name:box(o) for o in sc.objects if o.type=='MESH' and o.display_type!='WIRE' and not o.name.startswith(('Pince','J2 ','J3 '))}
for o in sc.objects:
 if o.name.startswith(('J2 ','J3 ','Guide','Doigt','Levier','Accès J')):o.hide_set(True)
def add(n,b):
 bpy.ops.mesh.primitive_cube_add(size=1,location=[sum(b[i:i+2])/2 for i in (0,2,4)])
 o=bpy.context.object;o.name=n;o.dimensions=[b[i+1]-b[i] for i in (0,2,4)]
 bpy.context.view_layer.update()
 assert box(o)==b
 return b
with open('../77-acces/faces.csv') as f:
 pos={r['Ref']:(float(r['X']),float(r['Z'])) for r in csv.DictReader(f,delimiter=';') if r['Version']=='H70' and r['Face']=='B.Cu'}
assert pos['J2']==(13,-2.05) and pos['J3']==(22,-.4)
env['FH12']=add('FH12',[9.8,16.2,4.3,6.3,-10.1,6])
env['ACH']=add('ACH',[19.85,24.15,4.3,5.7,-3.1,2.3])
def test(n,b,obs):
 for k,a in obs.items():
  g=max(max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4))
  w.writerow([n,k,round(g,4),round(g-.5,4)])
with open('jeux.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Cas','Obstacle','Séparation_mm','Réserve_mm'])
 for n in ('FH12','ACH'):
  test(n,env[n],{k:a for k,a in env.items() if k!=n and not k.startswith('PCB')})
 for n,h,z in [('H77',7,-.4),('Bas',6.6,-.4),('Décalé',6.6,-.8),('Tirette',6.4,-.8)]:
  b=[19,25,5.7,h,round(z-3,2),round(z+3,2)]
  if n=='Tirette':add('Prise décalée',b)
  test(n+' fermé',b,{'Capot':[0,105.5,7.3,8.3,-15.05,14.95]})
  obs={k:a for k,a in env.items() if k!='ACH' and k not in ('ancrage1','lame1','bec1')}
  obs['Capot ouvert']=box(sc.objects['Capot ouvert'])
  test(n+' course',b[:3]+[33]+b[4:],obs)
  test(n+' doigt',[15,29,h,33,z-7,z+7],obs)
 # Tirette solidaire plate de 0,15 mm, hauteur déployée 4 mm.
 for n,b in [('Ruban rangé',[20,24,6.4,6.55,-9.8,-.8]),('Ruban levé',[20,24,6.4,10.4,-.95,-.8]),('Prise haute',[15,29,9,33,-7.8,6.2])]:
  test(n,b,dict(obs,**{'Capot':[0,105.5,7.3,8.3,-15.05,14.95]}) if n=='Ruban rangé' else obs)
  o=add(n,b)
  if n!='Ruban rangé':sc.objects[n].display_type='WIRE'
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(Path('Prise.blend').resolve()),compress=True)
