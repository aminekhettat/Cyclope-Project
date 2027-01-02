from base import *
sys.path.insert(0,'../156-distribution')
from cuivre4 import Point,LineString,sh,poly
b=k.LoadBoard(str(src/'Cyclope.kicad_pcb'))
domain=sh.box(119.6,64.7,123.05,69.3)
for r in [.25,.2]:
 area=domain
 for t in b.GetTracks():
  n=t.GetNetname()
  if n=='VRTC':continue
  if isinstance(t,k.PCB_VIA):g=Point(xy(t.GetPosition())).buffer(.701 if r==.25 else .555)
  else:
   if n in ('V33','GND') and t.GetLayer()==0 and 120<xy(t.GetStart())[0]<121.7:continue
   g=LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6+r+.152)
  if domain.intersects(g):area=area.difference(g)
 print('Cuivre',r,area.bounds,area.area)
 for f in b.GetFootprints():
  if f.GetReference()=='C110':continue
  for a in f.Pads():
   p=k.SHAPE_POLY_SET();a.TransformShapeToPolygon(p,a.GetLayer(),0,500,k.ERROR_OUTSIDE)
   for g in poly(p):
    z=g.buffer(.152+r)
    if domain.intersects(z):
     if r==.25 and a.IsOnLayer(0):print(f.GetReference(),a.GetNumber(),a.GetNetname(),g.bounds)
     area=area.difference(z)
 print('Disponible',r,[(g.bounds,g.area) for g in sh.get_parts(area)])
