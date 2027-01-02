"""Chemins de signaux entre les deux côtés du passage sous J1."""
from base import *
sys.path.insert(0,'../156-distribution')
from cuivre4 import Point,LineString,sh,poly
from collections import defaultdict
b=k.LoadBoard(str(src/'Cyclope.kicad_pcb'))
layers=[0,2,6]
nets=['GPIO12','GPIO13','EN_CORE','SDA','ESP_EN','RUN','CLR2_N','BOOT','IO45_PD']
def rip(t):
 n=t.GetNetname()
 if n not in nets:return False
 l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):return (x,y) in [(106.3,82.52),(105.8,82.75),(107.9,80.9),(104.378,81.049),(105.65,80.77)]
 if n=='GPIO12':return l==6 and (max(y,v)>78.94 or min(x,u)>123)
 if n=='GPIO13':return l==6 and max(y,v)>81
 if n=='EN_CORE':return l==6 and min(x,u)>=100.2 and max(y,v)>73.39
 if n=='SDA':return l==6 and min(x,u)>=103.09 and max(y,v)>80.1
 if n=='ESP_EN':return l==6 and max(y,v)>81 or l==2 and max(y,v)>81
 if n=='RUN':return l==6 and max(y,v)>82 or l==2 and max(y,v)>80.4 and min(x,u)>=105
 if n=='CLR2_N':return l in [2,6] and min(x,u)>=103.58 and max(y,v)>80.39
 if n=='BOOT':return l==2 and max(y,v)>80.7 or l==0 and min(x,u)>=105.65 and max(y,v)>80.72
 if n=='IO45_PD':return l in [0,2] and max(y,v)>81
 return False
outline=sh.Polygon([(76.5,63),(128,63),(128,82.55),(107,82.55),(107,83.45),(76.5,83.45)]).buffer(-.566).intersection(sh.box(90,71,128,84))
obs=defaultdict(list);blocks=[]
remove=set(nets[:int(sys.argv[1])])
for t in b.GetTracks():
 n=t.GetNetname()
 if n in remove and rip(t):continue
 if isinstance(t,k.PCB_VIA):
  c=Point(xy(t.GetPosition()))
  for l in layers:obs[l].append((n,c.buffer(.416)))
  blocks.append(c.buffer(.701))
 else:
  l=t.GetLayer()
  c=LineString([xy(t.GetStart()),xy(t.GetEnd())])
  if l in layers:obs[l].append((n,c.buffer(t.GetWidth()/2e6+.216)))
  blocks.append(c.buffer(t.GetWidth()/2e6+.401))
for f in b.GetFootprints():
 for a in f.Pads():
  for l in layers:
   if not a.IsOnLayer(l):continue
   p=k.SHAPE_POLY_SET();a.TransformShapeToPolygon(p,l,0,500,k.ERROR_INSIDE)
   for s in poly(p):
    obs[l].append((a.GetNetname(),s.buffer(.216)))
    blocks.append(s.buffer(.401))
def parts(p):return [g for g in sh.get_parts(p) if g.area>.00001]
freedom=outline.buffer(-.185).difference(sh.union_all([g for g in blocks if outline.intersects(g)]))
for l in layers:
 area=outline.difference(sh.union_all([g for key,g in obs[l] if outline.intersects(g)]))
 for g in parts(area):
  x,y,u,v=g.bounds
  if u-x>2 and v>=80.5 and x<120 and u>99:
   print(l,*(round(i,3) for i in [x,y,u,v]),'sites',*[','.join(str(round(i,2)) for i in z.bounds) for z in parts(g.intersection(freedom))][:12])
   for c in [104.4,105.8,107.9,111.05,115.15]:
    z=g.intersection(LineString([(c,79.8),(c,83)]))
    if z.length>0:print(c,[(round(p.bounds[1],3),round(p.bounds[3],3)) for p in sh.get_parts(z)])
