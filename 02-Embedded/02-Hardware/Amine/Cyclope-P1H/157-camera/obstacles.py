"""Lecture sur copie pour dégager les deux étranglements de routage."""
from cuivre import *
b=k.LoadBoard(str(base/file))
zones=[('couloir',103.5,80,107,83),('bord',86.5,63,121,63.85)]
for region,x,y,u,v in zones:
 print(region)
 for t in b.GetTracks():
  if not isinstance(t,k.PCB_VIA):continue
  p=xy(t.GetPosition())
  if not(x<=p[0]<=u and y<=p[1]<=v):continue
  near=[]
  for s in b.GetTracks():
   if not isinstance(s,k.PCB_VIA) and p in (xy(s.GetStart()),xy(s.GetEnd())):
    near.append((b.GetLayerName(s.GetLayer()),xy(s.GetStart()) if xy(s.GetStart())!=p else xy(s.GetEnd())))
  print(t.GetNetname(),p,*near)
