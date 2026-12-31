def grid(p):return tuple(round((x-o)*20) for x,o in zip(k.ToMM(p),(79,63)))
for t in list(b.GetTracks()):
 if t.GetNetname()=='GND' and grid(t.GetStart()) in [(455,348),(460,353),(460,370),(451,379)] and (isinstance(t,k.PCB_VIA) or grid(t.GetEnd()) in [(455,348),(460,353),(460,370)]):b.Delete(t)
def trajet(n,z,w,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer([k.F_Cu,k.B_Cu][z]);t.SetNet(b.FindNet(n));t.SetWidth(w*1000)
  t.SetStart(k.VECTOR2I_MM(79+.05*a[0],63+.05*a[1]));t.SetEnd(k.VECTOR2I_MM(79+.05*c[0],63+.05*c[1]));b.Add(t)
trajet('GND',1,100,(450,380),(441.4,371.4),(441.4,340.6),(442,340),(442,332))
trajet(next(t.GetNetname() for t in b.GetTracks() if t.GetNetname().endswith('/BAT')),0,240,(60,275),(52,275),(46,269),(30,269),(27,266),(27,251),(43,235),(96,235),(111,220))
