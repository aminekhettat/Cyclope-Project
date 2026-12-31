"""Lecture seule. Intersections de surfaces du faisceau dans l'assemblage."""
import bpy as b, csv,sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
lot=b.context.scene.get('lot_principal') or ('90' if b.data.filepath.endswith('Fronts.blend') else '93')
suffixe='b' if b.context.scene.get('lot_principal') else 'a'
objects={o.name:o for o in b.context.scene.objects if o.type=='MESH'}
parts={o.get('reference_pcb'):o.name for o in objects.values() if o.get('reference_pcb')}
assert len(parts)==(164 if lot=='90' else 161)
def verts(n):
 o=objects[n];return [o.matrix_world@v.co for v in o.data.vertices]
def tree(n,points):
 return BVHTree.FromPolygons(points,[list(p.vertices) for p in objects[n].data.polygons])
trees={n:tree(n,verts(n)) for n in objects}
wires=[f'82 J4.{i}' for i in range(1,7)]+[f'78 J1.{i} J5.{i}' for i in range(1,7)]+['79 WDI']+[f'Paire {i}' for i in range(4)]
links=list(csv.DictReader(open('cablage.csv',encoding='utf-8-sig'),delimiter=';'))
assert len(wires)==len(links)==17
for n,row in zip(wires,links):
 if n.startswith('82'):assert objects[n]['signal']==row['Signal']
def joints(j):
 if j<6:return [f'82 contact J4.{j+1}',f'82 contact J1.{j+1}','F7 J1']
 if j<12:return [f'78 contact J5.{j-5}',f'78 contact J1.{j-5}']
 if j==12:return [parts['TP46'],'79 J6']
 return [f'F7 J{j-11}',f'T66 {"A" if j<15 else "B"} J{1+(j-13)%2}']
def centre(n):
 pts=verts(n)
 return sum(pts,Vector((0,0,0)))/len(pts)
def facteur(p,a,c):
 # Déplacement nul dans les enveloppes des contacts, plein à 5 mm.
 u=min(1.,max(0.,(min((p-a).length,(p-c).length)-1.5)/3.5))
 return u*u*(3-2*u)
with open('passage'+lot+suffixe+'.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['fil','signal','axe','déplacement_mm','intersections_hors_contacts'])
 for j,(n,row) in enumerate(zip(wires,links)):
  ends=joints(j)
  hits={m for m,g in trees.items() if m!=n and trees[n].overlap(g)}
  assert hits==set(ends),(n,hits,ends)
  a,c=map(centre,ends[:2]);points=verts(n);coef=[facteur(p,a,c) for p in points]
  assert max(coef)==1
  w.writerow([n,row['Signal'],'nominal',0,''])
  for axis,v in zip('XYZ',[(1,0,0),(0,1,0),(0,0,1)]):
   for mm in [-.5,-.25,-.1,.1,.25,.5]:
    delta=Vector(v)*mm
    mesh=tree(n,[p+delta*t for p,t in zip(points,coef)])
    hits=sorted(m for m,g in trees.items() if m!=n and m not in ends and mesh.overlap(g))
    w.writerow([n,row['Signal'],axis,mm,' | '.join(hits)])
