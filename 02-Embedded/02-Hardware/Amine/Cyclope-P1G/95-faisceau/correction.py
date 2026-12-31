"""Contrôle du volume maximal des deux MLCC 1206 et du trajet INH. Unités Blender en mm."""
import bpy as b, csv
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
s=b.context.scene
b.context.preferences.filepaths.save_version=0
lot='90' if b.data.filepath.endswith('Fronts.blend') else '93'
objs={o.name:o for o in s.objects if o.type=='MESH'}
parts={o.get('reference_pcb'):o for o in objs.values() if o.get('reference_pcb')}
def points(o):return [o.matrix_world@v.co for v in o.data.vertices]
def tree(o,pts=None):return BVHTree.FromPolygons(pts if pts else points(o),[list(p.vertices) for p in o.data.polygons])
for r in ['C36','C40']:
 o=parts[r]
 assert abs(o.location.y-o.dimensions.y/2-2.5196)<.0001
 o.dimensions=(3.40,1.90,1.80)
 o.location.y=2.5196+.95
 o['modele']='Samsung L W T max et réserve de brasure 0,10 mm'
b.context.view_layer.update()
obs={n:tree(o) for n,o in objs.items()}
for n in list(obs):
 if n.startswith(("82 J4.","Paire ")):del obs[n]
import math
def arrondi(pts):
 pts=list(map(Vector,pts));res=[pts[0]];rmin=100.
 # Partager la longueur des segments selon les tangentes des arcs adjacents.
 angles=[math.pi/2]+[(a-m).angle(c-m)/2 for a,m,c in zip(pts,pts[1:],pts[2:])]+[math.pi/2]
 cot=[1/math.tan(t) for t in angles]
 for j,(a,m,c) in enumerate(zip(pts,pts[1:],pts[2:]),1):
  u=(a-m).normalized();v=(c-m).normalized()
  t=angles[j]
  if t>1.5707:continue
  r=min(.98*(a-m).length/(cot[j-1]+cot[j]),.98*(c-m).length/(cot[j]+cot[j+1]),.85 if j<=3 else 2.1)
  l=r*cot[j];rmin=min(r,rmin)
  k=m+(u+v).normalized()*(r/math.sin(t))
  A=m+l*u-k;B=m+l*v-k
  for i in range(25):res.append(k+r*A.normalized().slerp(B.normalized(),i/24))
 res.append(pts[-1])
 return res,rmin
with open('lignes'+lot+'.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['fil','signal','axe_mm','rayon_min_mm','intersections'])
 for i,(x,z) in enumerate(zip([35.82,33.58,32.46,31.34,30.22,26.86],[-5.32,-3.08,-1.96,-.84,.28,3.64]),1):
  u=[-3.64,-2.495,-1.35,-.205,.94,3.21][i-1]
  path=[(x,2.96,5.65),(x,4.25,5.65),(x,4.25,u+.70),(x,5.37,u),(38.6,5.37,u),(46,4.76,u),(51,5.6,u),(53.8,5.6,u),(54.87,6.39,z),(56.8,6.39,z)]
  if i==6:path=[path[0],(x,6.6,5.65),(x,6.6,u),(38.6,6.6,u),(46,5.6,u)]+path[6:]
  name=f'82 J4.{i}';old=objs[name]
  pts,r=arrondi(path)
  curve=b.data.curves.new('Trajet '+str(i),'CURVE');curve.dimensions='3D';curve.bevel_depth=.22;curve.bevel_resolution=5;curve.use_fill_caps=True
  poly=curve.splines.new('POLY');poly.points.add(len(pts)-1)
  for v,p in zip(poly.points,pts):v.co=(*p,1)
  o=b.data.objects.new('Forme',curve);s.collection.objects.link(o)
  b.ops.object.select_all(action='DESELECT');o.select_set(True);b.context.view_layer.objects.active=o;b.ops.object.convert(target='MESH')
  o=b.context.object
  old.data=o.data;old.data.materials.append(b.data.materials.get(name))
  b.data.objects.remove(o,do_unlink=True)
  b.context.view_layer.update()
  obs[name]=tree(old)
  length=sum((a-c).length for a,c in zip(pts,pts[1:]))
  hits=[n for n,g in obs.items() if n not in (name,'F7 J1',f'82 contact J4.{i}',f'82 contact J1.{i}') and obs[name].overlap(g)]
  w.writerow([i,old['signal'],round(length,3),round(r,3),' '.join(hits)])
  print(i,hits)
# Réserver un couloir entre D1 et la descente TEMPA.
src=Path('../66-fils/assemblage.py').read_text()
exec(src[src.index('def fil('):src.index("with open('faisceau.csv'")].replace('o=b.context.object;t=tree(o)','''o=b.context.object
 old.data=o.data
 b.data.objects.remove(o,do_unlink=True)
 b.context.view_layer.update()
 o=old;t=tree(o)''').replace('if n in [start,end]','if n in [name,start,end]').replace('base[name]=t','base[name]=t'))
rayon=.18
base=obs
with open('sondes'+lot+'.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['départ','arrivée','longueur_axe_mm','contacts'])
 for i in range(4):
  errors=[]
  old=objs['Paire '+str(i)]
  mat=old.data.materials[0] if old.data.materials else None
  sign=-1 if i<2 else 1;j=i%2;z0=-4+sign*(1-2*j)*2.8
  z=(-5.1 if i<2 else .6)+(j-.5)*.89*(1 if i<2 else -1)
  start='T66 '+('A' if i<2 else 'B')+' J'+str(j+1);end='F7 J'+str(i+2)
  pts=[(33.5,sign*6.45,z0),(35,sign*(6.32 if i>=2 else 5.9),z0),(39,sign*5.9,z)]
  if i<2:
   x=[72.77,75.4][j]
   pts += [(48,-5.9,z),(51.7,-5.9,z),(51.7,7.24,z),(71,7.26,z)]
   if j:pts += [(73.72,7.24,z),(73.72,7.18,-7.3),(75.4,7.18,-7.9)]
   else:pts += [(x,7.24,z)]
   pts += [(x,7.18,-8.6),(x,6.48,-9.55)]
  else:
   pts[-1]=(39,6.65,z)
   pts += [(39.85,7.21,z),(55,7.21,z),(57.9,7.13+.10*j,z),(58.47,6.20+1.02*j,z),(59.32,6.20+1.02*j,[-.4,1.6][j]),(60.6,6.48,[-.4,1.6][j])]
  dist=fil(old.name,pts,sign)
  if mat:old.data.materials.append(mat)
  w.writerow([start,end,round(dist,3),errors])
  print('sonde',i,errors)
for r in ["C36","C40"]:
 o=parts[r]
 assert not [n for n,g in obs.items() if n not in [o.name,"PCB • contour KiCad"] and obs[o.name].overlap(g)],r
s['variante']='95 câblage révisé sur carte '+lot
s['lot_principal']=lot
b.ops.wm.save_as_mainfile(filepath=str(Path('Banc'+lot+'.blend').resolve()))
