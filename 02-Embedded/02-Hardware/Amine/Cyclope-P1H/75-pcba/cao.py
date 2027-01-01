"""Lecture seule de H74, export de la variante avec appui dans H75."""
from pathlib import Path
import bpy,csv,math
from mathutils import Vector
assert Path(bpy.data.filepath).name=='X55-M50.blend'
base=Path.cwd()
def bounds(o):
 p=[o.matrix_world@Vector(v) for v in o.bound_box]
 return [fn(q[i] for q in p) for i in range(3) for fn in (min,max)]
env={o.name:bounds(o) for o in bpy.context.scene.objects if o.type=='MESH' and o.display_type!='WIRE'}
assert 'Aluminium 0.30' in env
# Les boîtes du plan RFQ ne sont pas toutes présentes dans le modèle de travail H74.
for r in csv.DictReader(open('../01-faisabilite/Integration.csv'),delimiter=';'):
 if r['Objet'] in ('U1','U2','U3','L1'):env['Ancien '+r['Objet']]=[float(r[k]) for k in ('Xmin','Xmax','Ymin','Ymax','Zmin','Zmax')]
def gap(a,b):
 d=[max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4)]
 return math.hypot(*[max(g,0) for g in d]) if max(d)>=0 else max(d)
with open('jeu.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Zone','Voisin','Jeu_mm'])
 for name,b in [('Base',[37.3,39.7,-7.7,.7,2.3,3.9]),('Tête',[38,39,.7,3.3,2.6,3.6])]:
  bpy.ops.mesh.primitive_cube_add(size=1,location=[(b[i]+b[i+1])/2 for i in (0,2,4)])
  obj=bpy.context.object;obj.name='Appui '+name;obj.dimensions=[b[i+1]-b[i] for i in (0,2,4)]
  obj.color=(.8,.12,.1,1)
  bpy.context.view_layer.update()
  for n,a in env.items():
   g=gap(a,bounds(obj))
   if g<1 or n in ('U4 antenne RFQ','Aluminium 0.30'):print(name,n,round(g,4))
   if n=='Ancien U2' and name=='Tête':assert abs(g+.5)<.0001
   else:assert g>-.0001
   w.writerow([name,n,round(g,5)])
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(base/'X55-appui.blend'),compress=True)
