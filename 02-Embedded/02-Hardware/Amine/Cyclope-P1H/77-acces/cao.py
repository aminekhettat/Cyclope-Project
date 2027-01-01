"""Gabarit de service A77. Unités en mm. Ouvrir la copie H75 au démarrage."""
import bpy,csv,math
from pathlib import Path
from mathutils import Vector
assert Path(bpy.data.filepath).name=='X55-appui.blend'
sc=bpy.context.scene
assert abs(sc.unit_settings.scale_length-.001)<1e-8
def bounds(o):
 pts=[o.matrix_world@Vector(v) for v in o.bound_box]
 return [fn(p[i] for p in pts) for i in range(3) for fn in (min,max)]
env={o.name:bounds(o) for o in sc.objects if o.type=='MESH' and o.display_type!='WIRE'}
def block(n,b,wire=False):
 bpy.ops.mesh.primitive_cube_add(size=1,location=[sum(b[i:i+2])/2 for i in (0,2,4)])
 o=bpy.context.object;o.name=n;o.dimensions=[b[i+1]-b[i] for i in (0,2,4)]
 o.color=(.03,.4,.7,1) if not wire else (1,.2,.04,1)
 if wire:o.display_type='WIRE'
 bpy.context.view_layer.update()
 return bounds(o)
def gap(a,b):
 d=[max(a[i]-b[i+1],b[i]-a[i+1]) for i in (0,2,4)]
 return math.hypot(*(max(x,0) for x in d)) if max(d)>=0 else max(d)
xy={r['Ref']:(float(r['X']),float(r['Z'])) for r in csv.DictReader(open('faces.csv'),delimiter=';') if r['Version']=='H70' and r['Face']=='B.Cu'}
old={k:env.pop(k) for k in list(env) if k.startswith('Pince')}
for k in old:bpy.data.objects[k].hide_set(True)
for k,w,h,t in [('J2',5,15,2),('J3',4.3,5.4,1.4)]:
 x,z=xy[k];env[k]=block(k+' hypothèse',[x-w/2,x+w/2,4.3,4.3+t,z-h/2,z+h/2])
# Couvercle à 90 degrés, axe X au bord supérieur extérieur.
env['Capot ouvert']=block('Capot ouvert',[0,105.5,8.3,38.3,13.95,14.95],True)
def leaf(sign):
 y=8.3 if sign==1 else -8.7
 for n,a,b,z,Z in [('ancrage',0,4,8,10),('lame',3,4,-10,8),('bec',1,3,-10,-8)]:
  yield n,[61,75,*sorted([y+sign*a,y+sign*b]),z,Z]
new={}
for s in (1,-1):
 for n,b in leaf(s):
  key=n+str(s);new[key]=block(key,b)
volume=sum(math.prod(b[i+1]-b[i] for i in (0,2,4)) for b in new.values())
assert abs(volume-840)<.01,volume
with open('passages.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Geste Largeur_mm Obstacle Jeu_mm'.split())
 for k in ('J2','J3','SW1','SW2','SW3'):
  x,z=xy[k]
  for size in (6,10,14,18):
   r=size/2
   b=[x-r,x+r,env[k][3],33,z-r,z+r]
   if size==10:block('Accès '+k,b,True)
   if k.startswith('J'):
    obstacles={n:a for n,a in env.items() if n!=k}
    for n,a in obstacles.items():w.writerow(['ouvert',k,size,n,round(gap(b,a),4)])
   else:
    b[2]=8.3
    for tag,group in [('RFQ',old),('PA11',new)]:
     for n,a in group.items():w.writerow([tag,k,size,n,round(gap(b,a),4)])
 for n,a in new.items():
  w.writerow(['PA11','USB',12,n,round(gap([39,51,-10,10,-35,-14.05],a),4)])
 # Préhension solidaire de la fiche. Tige 6 mm et doigts au-dessus des composants.
 for label,b in [("Guide",[19,25,5.7,7,-3.4,2.6]),("Doigt",[15,29,7,33,-7.4,6.6]),("Levier J2",[9,14,6.3,10,-8.05,3.95])]:
  block(label,b,True)
  for n,a in env.items():
   if n!=("J2" if label=="Levier J2" else "J3"):w.writerow(["guide",label,b[1]-b[0],n,round(gap(b,a),4)])
# Rotation du capot et de la lame positive, boîte englobante à chaque degré.
with open('rotation.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Angle Objet Obstacle Jeu_mm'.split())
 for deg in range(91):
  c=math.cos(math.radians(deg));s=math.sin(math.radians(deg))
  for k,b in {'Capot':[0,105.5,7.3,8.3,-15.05,14.95],**{n:a for n,a in new.items() if n.endswith('1') and '-' not in n}}.items():
   pts=[(8.3+c*(y-8.3)-s*(z-14.95),14.95+s*(y-8.3)+c*(z-14.95)) for y in b[2:4] for z in b[4:]]
   # La boîte englobante devient pessimiste à proximité du bord supérieur.
   a=b[:2]+[fn(p[i] for p in pts) for i in (0,1) for fn in (min,max)]
   g,n=min((gap(a,v),n) for n,v in env.items() if n!='Capot ouvert')
   w.writerow([deg,k,n,round(g,5)])
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(Path('Acces.blend').resolve()),compress=True)
