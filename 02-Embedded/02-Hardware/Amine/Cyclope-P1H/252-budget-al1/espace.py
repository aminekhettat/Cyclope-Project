"""Surface extérieure à tout cuivre étranger fixe sur In2. Relaxation géométrique uniquement."""
from topologie import *
from cuivre4 import Point,LineString,poly
import json
l=k.In2_Cu;obs=[]
pr=json.loads(pcb.with_suffix('.kicad_pro').read_text())
assert len(pr['net_settings']['classes'])==1 and pr['net_settings']['classes'][0]['clearance']==.15
assert pr['board']['design_settings']['rules']['min_copper_edge_clearance']==.5
for t in b.GetTracks():
 if t.GetNetname()=='AL1':continue
 if isinstance(t,k.PCB_VIA):
  if t.IsOnLayer(l):obs.append(Point(xy(t.GetPosition())).buffer(t.GetWidth(l)/2e6,quad_segs=12))
 elif t.GetLayer()==l:
  assert t.GetClass()=='PCB_TRACK'
  obs.append(LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6,quad_segs=12))
for z in b.Zones():
 if z.GetNetname()!='AL1' and z.IsOnLayer(l):obs.extend(poly(z.GetFilledPolysList(l)))
for f in b.GetFootprints():
 for pad in f.Pads():
  if pad.GetNetname()!='AL1' and pad.IsOnLayer(l):
   q=k.SHAPE_POLY_SET();pad.TransformShapeToPolygon(q,l,0,1000,k.ERROR_INSIDE)
   obs.extend(poly(q))
bounds=b.GetBoardEdgesBoundingBox()
print('bounds',xy(bounds.GetOrigin()),xy(bounds.GetEnd()))
# Enveloppe rectangulaire du PCB, sans déduire le décrochement ni l'exclusion antenne.
outer=sh.box(*xy(bounds.GetOrigin()),*xy(bounds.GetEnd())).buffer(-.5)
allobs=sh.union_all(obs)
rows=[]
maxparts=[]
for gap in [.15]:
 room=outer.difference(allobs.buffer(gap,quad_segs=12)).union(area[2]).union(sh.union_all(holes))
 for a,z in [(0,1),(2,4)]:
  parts=[p for p in sh.get_parts(room) if p.covers(holes[a].centroid)]
  assert len(parts)==1 and parts[0].covers(holes[z].centroid)
  part=parts[0]
  maxparts.append(part)
  other=[str(i) for i in range(len(holes)) if part.covers(holes[i].centroid)]
  assert area[2].is_valid
  island,=[p for p in sh.get_parts(area[2]) if p.distance(holes[a])<.0001]
  assert island.distance(holes[z])<.0001
  d=holes[a].centroid.distance(holes[z].centroid)
  for extent in [.25,.5,1,2,100]:
   free=part.intersection(island.buffer(extent)) if extent<100 else part
   rows.append([gap,a,z,d,island.area,extent,free.area,' '.join(other)])
  print(rows[-1],flush=True)
with open('Espace.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Jeu_mm Via1 Via2 Distance_mm Surface_mm2 Extension_mm Maximum_mm2 Vias_accessibles'.split());w.writerows(rows)
