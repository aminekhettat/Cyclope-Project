"""Recherche continue dans le cuivre libre, sans imposer de grille de routage."""
import sys
sys.path.insert(0,'../156-distribution')
from cuivre4 import *
import tempfile,shutil
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/'H227'
 shutil.copytree('../227-sda/Liaisons',p)
 b=k.LoadBoard(str(p/'Cyclope.kicad_pcb'))
 region=sh.box(105,69,122,84)
 obs=defaultdict(list)
 for t in b.GetTracks():
  n=t.GetNetname()
  if not t.IsOnLayer(0) or n=='V33':continue
  if isinstance(t,k.PCB_VIA):s=Point(xy(t.GetPosition())).buffer(t.GetWidth(0)/2e6)
  else:
   assert t.GetClass()=='PCB_TRACK'
   s=LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6)
  if region.intersects(s):obs[n].append(s)
 for f in b.GetFootprints():
  for a in f.Pads():
   if not a.IsOnLayer(0) or a.GetNetname()=='V33':continue
   q=k.SHAPE_POLY_SET();a.TransformShapeToPolygon(q,0,0,1000,k.ERROR_INSIDE)
   obs[a.GetNetname()].extend(s for s in poly(q) if region.intersects(s))
 source=Point(110.495,76.995)
 targets={'U3':Point(114.975,78.975),'C8':Point(113.465,80.635),'C9':Point(115.925,81.005)}
 def libre(radius,exclude=''):
  d=region.difference(sh.union_all([s.buffer(radius) for n,v in obs.items() if not exclude or n!=exclude for s in v]))
  return next((g for g in sh.get_parts(d) if g.covers(source)),Polygon())
 with open('Passage.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Rayon_mm Retrait Aire_mm2 Marge_cadre_mm U3 C8 C9'.split())
  for r in [.240,.217,.200,.175,.150,.125,.100]:
   for excl in ['']+(sorted(obs) if r==.240 else []):
    g=libre(r,excl)
    w.writerow([r,excl,g.area,g.distance(region.boundary),*[int(g.covers(pt)) for pt in targets.values()]])
