import bpy,csv,math
from pathlib import Path
from mathutils import Vector
sc=bpy.context.scene
assert Path(bpy.data.filepath).name=='Pack102540.blend'
for o in list(sc.objects):
 if o.name.startswith(('CAM1','J2','J3','Accès J','Levier','Guide','Doigt')):bpy.data.objects.remove(o,do_unlink=True)
with bpy.data.libraries.load(str(next(Path('..').glob('119-*/Plage.blend')).resolve())) as (s,d):
 d.objects=[n for n in s.objects if n.startswith(('CAM1','J2 ','J3 indicatif','Guide J3','Verrou ouvert')) and n not in ['J2 RFQ','J2 hypothèse']]
for o in d.objects:sc.collection.objects.link(o)
bpy.context.view_layer.update()
def bounds(o):
 p=[o.matrix_world@Vector(v) for v in o.bound_box]
 return [fn(q[i] for q in p) for i in range(3) for fn in (min,max)]
env={o.name:bounds(o) for o in sc.objects if o.type=='MESH'}
def gap(a,b):
 v=[max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4)]
 return math.hypot(*(max(x,0) for x in v)) if max(v)>=0 else max(v)
def save(file,rows):
 with open(file,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(rows)
save('Volumes.csv',[['Objet','Xmin','Xmax','Ymin','Ymax','Zmin','Zmax']]+[[n,*map(lambda x:round(x,5),a)] for n,a in sorted(env.items())])
C=env['Cavité'];pcb=env['PCB unique']
items=[]
for row in csv.DictReader(open('Implantation.csv'),delimiter=';'):
 r=row['Repere']
 if r in ['J1','J2','J3','U4','SW1','SW2','SW3']:continue
 l,u,v,w=[float(row[s]) for s in ('Xmin','Xmax','Zmin','Zmax')]
 h={'T':.04,'U':1.6,'Q':1.6,'C':1.35,'R':.55,'L':1.2,'D':1.1}[r[0]]
 a=[l,u,*([pcb[3],pcb[3]+h] if int(row['Dos']) else [pcb[2]-h,pcb[2]]),v,w]
 items.append((r,a))
 bpy.ops.mesh.primitive_cube_add(size=1,location=[sum(a[i:i+2])/2 for i in (0,2,4)])
 o=bpy.context.object;o.name='PCBA '+r;o.dimensions=[a[i+1]-a[i] for i in (0,2,4)]
 o.color=(.12,.46,.65,1) if r[0]=='U' else (.7,.53,.2,1)
rows=[['Obstacle','Voisin','Jeu_mm']]
for n,a in sorted(env.items()):
 if n.startswith(('CAM1','J2 ','J3 ','Guide J3','Verrou','Aluminium','Retour','102540','Protection','Sonde','U4','Appui','SW','J1')):
  val,r=min((gap(a,b),r) for r,b in items);rows.append([n,r,round(val,5)])
for n,t in [('Guide J3','Verrou ouvert'),('Aluminium','U4 antenne'),('102540','PCB unique'),('102540','Aluminium'),('102540','U4 antenne'),('CAM1 acier','PCB unique'),('Guide J3','SW3')]:
 a,b=[next(v for k,v in env.items() if k.startswith(j)) for j in (n,t)]
 rows.append([n,t,round(gap(a,b),5)])
save('Jeux.csv',rows)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(Path('Montage.blend').resolve()))
