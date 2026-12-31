def route(n,z,points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(z);t.SetWidth(100000);t.SetNet(nets[n]);t.SetStart(xy(*a));t.SetEnd(xy(*c));b.Add(t)
route('SYS',0,[(120.05,72.25),(118.9,72.25),(118.03,73.12),(114.55,73.12)])
route('INH',0,[(120.05,73.21),(119.31,73.21),(118.9,73.62),(118.85,73.62),(118.19,74.28),(118.19,74.46)])
