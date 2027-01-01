"""Tester les étranglements géométriques après remplissage des plans internes KiCad."""
import pcbnew as k,csv,math
from shapely.geometry import Polygon,Point,LineString
from shapely import union_all
def xy(v):return (v.x/1e6-70,70-v.y/1e6)
def pieces(g):return list(g.geoms) if hasattr(g,'geoms') else [g]
def test(b,layer,net):
 z=next(z for z in b.Zones() if z.GetLayer()==layer and z.GetNetname()==net)
 fill=z.GetFilledPolysList(layer)
 area=[]
 for i in range(fill.OutlineCount()):
  chain=fill.COutline(i)
  p=[xy(chain.CPoint(j)) for j in range(chain.PointCount())]
  if len(p)>=3:area.append(Polygon(p).buffer(0))
 vias=[];holes=[]
 for t in b.GetTracks():
  if t.GetNetname()!=net:continue
  if isinstance(t,k.PCB_VIA):
   p=Point(xy(t.GetPosition()));vias.append(p)
   area.append(p.buffer(t.GetWidth(layer)/2e6));holes.append(p.buffer(t.GetDrill()/2e6))
  elif t.GetLayer()==layer:area.append(LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6))
 for f in b.GetFootprints():
  for p in f.Pads():
   if not p.GetDrillSize().x or p.GetNetname()!=net:continue
   if p.GetDrillSize().x!=p.GetDrillSize().y:continue
   point=Point(xy(p.GetPosition()))
   area.append(point.buffer(min(p.GetSize().x,p.GetSize().y)/2e6))
   holes.append(point.buffer(p.GetDrillSize().x/2e6))
 cu=union_all(area).difference(union_all(holes))
 rows=[]
 for w in [.18,.185,.19,.195,.2,.205,.21,.215,.22,.225,.23,.235,.24,.25,.26,.27,.28,.29,.30,.305,.31,.315,.32,.325,.33,.34]:
  body=cu if w==0 else cu.buffer(-w/2,quad_segs=4)
  chunks=sorted(pieces(body),key=lambda p:p.area,reverse=True)
  main=chunks[0]
  # Test de proximité des centres des vias, tolérance conservée avant/après érosion.
  hits=sum(main.distance(p)<=w/2+.12 for p in vias)
  if net=="V33":
   for p in vias:detail.append([round(p.x+70,4),round(70-p.y,4),w,round(main.distance(p),5),int(main.distance(p)<=w/2+.12)])
  rows.append([net,w,round(cu.area,2),len(chunks),round(main.area,2),hits,len(vias)])
 return rows
detail=[]
table=[['Plan','Largeur_test_mm','Cuivre_mm2','Polygones','Principal_mm2','Vias_proches_principal','Total_vias']]
b=k.LoadBoard('KiCad/Cyclope.kicad_pcb')
for l,n in ((k.In1_Cu,'GND'),(k.In2_Cu,'V33')):table+=test(b,l,n)
with open('SeuilPlan.csv','w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(table)
with open('SeuilVias.csv','w') as f:
 csv.writer(f,delimiter=';',lineterminator='\n').writerows([['X_mm','Y_mm','Largeur_mm','Distance_principal_mm','Proche'],*sorted(detail)])
