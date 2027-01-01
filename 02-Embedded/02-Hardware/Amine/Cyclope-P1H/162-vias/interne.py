from chercher import *
b=load()
with open('Interne.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 for t in b.GetTracks():
  n=t.GetNetname()
  if n!='CLR2_N' and not (t.IsOnLayer(k.In2_Cu) or isinstance(t,k.PCB_VIA)):continue
  a,c=xy(t.GetStart()),xy(t.GetEnd())
  if not LineString([a,c]).intersects(sh.box(121,75,127,79)) and n!='CLR2_N':continue
  v=isinstance(t,k.PCB_VIA)
  w.writerow([n,'via' if v else b.GetLayerName(t.GetLayer()),*a,*c,(t.GetWidth(k.F_Cu) if v else t.GetWidth())/1e6])
 for f in b.GetFootprints():
  for p in f.Pads():
   if not p.IsOnLayer(k.B_Cu):continue
   x,y=xy(p.GetPosition())
   if 120.5<x<127.5 and 74.5<y<79.5:bb=p.GetBoundingBox();w.writerow([f.GetReference(),p.GetNetname(),*xy(bb.GetOrigin()),*xy(bb.GetEnd())])
