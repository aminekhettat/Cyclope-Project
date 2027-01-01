"""Empreintes et ouvertures de pâte locales, côté composant, sans compensation usine."""
import sys
sys.path.insert(0,'../179-diagonale')
from essai179 import *
from shapely.geometry import Point,LineString
b=load(Path('../164-diodes/Renfort'))
holes=[]
for t in b.GetTracks():
 if isinstance(t,k.PCB_VIA):holes.append(('via',t.GetNetname(),*xy(t.GetPosition()),t.GetDrill()/2e6,0))
for f in b.GetFootprints():
 for p in f.Pads():
  if p.GetDrillSize().x:
   assert p.GetDrillSize().x==p.GetDrillSize().y or p.GetOrientationDegrees()%180==0
   holes.append((f.GetReference()+'.'+p.GetNumber(),p.GetNetname(),*xy(p.GetPosition()),p.GetDrillSize().x/2e6,(p.GetDrillSize().y-p.GetDrillSize().x)/2e6))
assert len(holes)==336
def pol(p,l):
 q=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(q,l,0,100,k.ERROR_INSIDE)
 return sh.union_all(list(poly(q)))
rows=[];eps=[]
for l,c in [(k.F_Paste,k.F_Cu),(k.B_Paste,k.B_Cu)]:
 paste=[];ep=[]
 for f in b.GetFootprints():
  for p in f.Pads():
   if p.IsOnLayer(l):paste.append((f.GetReference(),pol(p,l)))
   if p.IsOnLayer(c) and not p.GetDrillSize().x and p.GetPinFunction()=='EP':
    ep.append((f.GetReference(),p.GetNumber(),pol(p,c)))
 assert paste
 total=sh.union_all([g for _,g in paste])
 for ref,num,g in ep:
  local=g.intersection(total)
  eps.append([ref,num,b.GetLayerName(c),g.area,local.area,100*local.area/g.area])
 for typ,net,x,y,r,dy in holes:
  pt=Point(x,y) if not dy else LineString([(x,y-dy),(x,y+dy)])
  gap=pt.distance(total)-r
  if gap>.201:continue
  dist,ref=min((pt.distance(g),ref) for ref,g in paste)
  area=pt.buffer(r,quad_segs=64).intersection(total).area
  rows.append([b.GetLayerName(l),typ,net,x,y,ref,round(gap,6),area])
for n,cols,data in [('Pate','Couche Type Net X Y Composant Jeu_mm Chevauchement_mm2',rows),('Thermique','Ref Numero Couche Cuivre_mm2 Pate_mm2 Couverture_pct',eps)]:
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(cols.split());w.writerows(sorted(data))
 print(n,len(data),sorted(data)[:2])
print('superpositions',sum(r[-1]>0 for r in rows))
