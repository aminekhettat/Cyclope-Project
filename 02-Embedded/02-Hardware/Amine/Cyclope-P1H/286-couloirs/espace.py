from base import *
sys.path.insert(0,'../156-distribution')
from cuivre4 import Point,LineString,sh,poly
from collections import defaultdict
b=k.LoadBoard(str(src/'Cyclope.kicad_pcb'))
layers=[0,2,6]
obs=defaultdict(list)
via=[]
for t in b.GetTracks():
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  via.append((n,*xy(t.GetPosition())))
  for l in layers:obs[l].append((n,Point(xy(t.GetPosition())).buffer(.416)))
 else:
  l=t.GetLayer()
  if l in layers:obs[l].append((n,LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6+.216)))
for f in b.GetFootprints():
 for a in f.Pads():
  for l in layers:
   if not a.IsOnLayer(l):continue
   p=k.SHAPE_POLY_SET();a.TransformShapeToPolygon(p,l,0,500,k.ERROR_INSIDE)
   for s in poly(p):obs[l].append((a.GetNetname(),s.buffer(.216)))
outline=sh.Polygon([(76.5,63),(128,63),(128,82.55),(107,82.55),(107,83.45),(76.5,83.45)]).buffer(-.566)
with open('Vias.csv','w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(via)
def analyse(n,x,y,u,v):
 region=sh.box(min(x,u)-3,min(y,v)-3,max(x,u)+3,max(y,v)+3)
 for l in layers:
  area=outline.intersection(region).difference(sh.union_all([g for key,g in obs[l] if key!=n and region.intersects(g)]))
  first=next((g for g in sh.get_parts(area) if g.covers(Point(x,y))),None)
  last=next((g for g in sh.get_parts(area) if g.covers(Point(u,v))),None)
  def bounds(g):return '-' if g is None else ','.join(str(round(t,2)) for t in g.bounds)
  print(n,l,bounds(first),bounds(last),int(first is not None and first==last),flush=True)
if __name__=='__main__':
 for a in [('GPIO12',97.4,81.1,124.25,78.95),('GPIO13',97.9,80.8,122.9,79.15),('SDA',103.09,80.9375,116.8,80.2),('EN_CORE',100.2,81,120,81.152),('VRTC',80.6,65.8,122.27,67.184),('CHGLED',77.75,67.6,112.425,64.925)]:analyse(*a)
