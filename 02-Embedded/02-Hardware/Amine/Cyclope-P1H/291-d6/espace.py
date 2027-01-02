from base import *
sys.path.insert(0,'../156-distribution')
from cuivre4 import Point,LineString,sh,poly
b=k.LoadBoard(str(src/'Cyclope.kicad_pcb'))
domain=sh.box(111.35,63.76,113.5,65.35)
for r in [.25,.225,.2]:
 area=domain
 for t in b.GetTracks():
  n=t.GetNetname()
  if isinstance(t,k.PCB_VIA):g=Point(xy(t.GetPosition())).buffer(.703)
  else:
   if n=='GND' or n in ['PWRON','CHGLED'] and t.GetLayer()==2:continue
   g=LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6+r+.155)
  if domain.intersects(g):area=area.difference(g)
 print('Cuivre',r,area.bounds,area.area)
 for f in b.GetFootprints():
  if f.GetReference()=='D6':continue
  for a in f.Pads():
   p=k.SHAPE_POLY_SET();a.TransformShapeToPolygon(p,a.GetLayer(),0,500,k.ERROR_OUTSIDE)
   for g in poly(p):
    z=g.buffer(.155+r if a.GetNetname()!='GND' else .25)
    if domain.intersects(z):
     print(f.GetReference(),a.GetNumber(),a.GetNetname(),g.bounds)
     area=area.difference(z)
 print('Disponible',r,[(g.bounds,g.area) for g in sh.get_parts(area)])
