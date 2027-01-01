"""Contrôle des repères directement sur la carte sauvegardée."""
import pcbnew as k,csv,math
from pathlib import Path
from collections import Counter
b=k.LoadBoard('KiCad/Cyclope.kicad_pcb')
def rows(name):return list(csv.reader(open(name+'.csv'),delimiter=';'))[1:]
bom={r:pose for _,r,*_,pose in rows('BOM')}
bodies=[]
fps=sorted(b.GetFootprints(),key=lambda f:f.GetReference())
for f in fps:
 if bom[f.GetReference()]!='CMS':continue
 fab=[o.GetBoundingBox() for o in f.GraphicalItems() if o.GetLayer() in (k.F_Fab,k.B_Fab) and o.GetClass()=='PCB_SHAPE']
 if fab:
  q=fab[0]
  for a in fab[1:]:q.Merge(a)
  bodies.append((f.GetReference(),f.GetLayer(),q))
table=[]
for f in fps:
 t=f.Reference();p=t.GetPosition();a=f.GetPosition();r=f.GetReference()
 assert t.IsVisible() and t.IsMirrored()==(f.GetLayer()==k.B_Cu) and t.GetLayer()==(k.F_SilkS if f.GetLayer()==k.F_Cu else k.B_SilkS),r
 assert t.GetTextHeight()==800000 and t.GetTextWidth()==560000 and t.GetTextThickness()==120000
 poly=k.SHAPE_POLY_SET();t.TransformTextToPolySet(poly,0,4000,k.ERROR_OUTSIDE)
 q=poly.BBox()
 gap=min(q.GetLeft()/1e6-76.5,128-q.GetRight()/1e6,q.GetTop()/1e6-63,(83.45 if q.GetRight()<=107000000 else 82.55)-q.GetBottom()/1e6)
 assert gap>=.19,(r,gap)
 risk=[n for n,h,q in bodies if f.GetLayer()==h and q.Intersects(poly.BBox())]
 table.append([r,int(f.GetLayer()!=0),round(t.GetDrawRotation().AsDegrees()),round(math.hypot(p.x-a.x,p.y-a.y)/1e6,3),p.x/1e6,p.y/1e6,' '.join(risk)])
assert set(bom)=={r[0] for r in table} and len(table)==166
with open('Reperes.csv','w') as stream:
 out=csv.writer(stream,delimiter=';',lineterminator='\n');out.writerow(['Repère','Dos','Angle_deg','Distance_origine_mm','X_KiCad_mm','Y_KiCad_mm','Recouvrement_possible_Fab']);out.writerows(table)
print('Corps modélisés',len(bodies),'risques',sum(bool(r[-1]) for r in table),'plus de 4 mm',sum(r[3]>4 for r in table),'maximum',max(r[3] for r in table))
print(Counter(a for r in table for a in r[-1].split()).most_common(10))
