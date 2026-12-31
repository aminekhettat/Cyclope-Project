def route(n,z,points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(z);t.SetWidth(100000);t.SetNet(nets[n]);t.SetStart(xy(*a));t.SetEnd(xy(*c));b.Add(t)
for t in list(b.GetTracks()):
 def pt(p):return tuple(round(a,3) for a in k.ToMM(p))
 if t.GetNetname()=="V33":
  for loc,move in [(t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)]:
   if pt(loc())==(109.25,65.8):move(xy(109.39,65.66))
 if t.GetLayer()!=2:continue
 a,c=pt(t.GetStart()),pt(t.GetEnd())
 if t.GetNetname().endswith('/USB5'):
  for node,q in [((108.8,66.45),(108.29,66.43)),((109.3,66.95),(108.775,66.915)),((109.35,66.95),(109.315,66.915))]:
   if a==node:t.SetStart(xy(*q))
   if c==node:t.SetEnd(xy(*q))
 if t.GetNetname().endswith('/UV') and a==(109.8,66.45):t.SetStart(xy(109.8,66.47))
route('UV',2,[(109.31,66.47),(109.8,66.47),(110.08,66.47)])
