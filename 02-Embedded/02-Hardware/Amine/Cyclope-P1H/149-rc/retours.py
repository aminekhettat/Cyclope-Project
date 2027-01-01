"""Comparer la référence des pistes F.Cu au remplissage réel de la masse In1."""
import pcbnew as k,csv
from shapely.geometry import LineString,Polygon,Point
from shapely import union_all
def analyse(file):
 b=k.LoadBoard(file)
 z=next(z for z in b.Zones() if z.GetLayer()==k.In1_Cu)
 p=z.GetFilledPolysList(k.In1_Cu)
 def xy(q):return (q.x/1e6,q.y/1e6)
 def poly(q):return Polygon([xy(q.CPoint(j)) for j in range(q.PointCount())]).buffer(0)
 ground=union_all([poly(p.COutline(i)) for i in range(p.OutlineCount())])
 losses={}
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA) or t.GetLayer()!=k.F_Cu:continue
  n=t.GetNetname()
  l=LineString([xy(t.GetStart()),xy(t.GetEnd())])
  if n in ('CHGLED','PWROK','ARM_N') and not file.startswith('..'):
   # Le seul défaut de couverture admis est l'antipad des vias de cette piste.
   holes=[Point(xy(v.GetPosition())).buffer(.352,quad_segs=64) for v in b.GetTracks() if isinstance(v,k.PCB_VIA) and v.GetNetname()==n]
   assert len(holes)=={'CHGLED':1,'PWROK':4,'ARM_N':5}[n] and l.difference(ground).difference(union_all(holes)).is_empty
  losses[n]=losses.get(n,0)+l.difference(ground).length
 return losses
a=analyse('../143-arm/KiCad/Cyclope.kicad_pcb')
b=analyse('KiCad/Cyclope.kicad_pcb')
with open('Retours.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Signal','Axe F.Cu hors plan H143 mm','H149 mm','Variation mm'])
 for n in sorted(set(a)|set(b)):
  x,y=a.get(n,0),b.get(n,0)
  w.writerow([n,round(x,5),round(y,5),round(y-x,5)])
