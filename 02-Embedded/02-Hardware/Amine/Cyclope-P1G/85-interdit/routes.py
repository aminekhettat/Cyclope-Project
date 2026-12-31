def route(n,z,points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(z);t.SetWidth(100000);t.SetNet(nets[n]);t.SetStart(xy(*a));t.SetEnd(xy(*c));b.Add(t)
def via(n,a):
 t=k.PCB_VIA(b);t.SetPosition(xy(*a));t.SetNet(nets[n]);t.SetWidth(300000);t.SetDrill(150000);b.Add(t)
route('SYS',0,[(115.51,74.76),(115.07,74.76),(114.55,74.24),(114.55,73.12)])
route('DRAIN',0,[(117.08,75.9),(117.605,75.9),(118.605,76.9)])
via('GND',(119.895,76.4))
via('RUN_EN',(116.06,75.90))
route('RUN_EN',12,[(116.06,75.9),(115.85,75.69),(115.85,73.45)])
route('INH',0,[(116.53,74.76),(117.14,74.76),(117.44,74.46),(118.19,74.46),(118.53,74.8),(118.53,76.035),(119.895,77.4)])
route('INH',10,[(119.45,66.65),(119.45,67.35),(118.55,68.25),(118.55,71.6),(116.53,73.62),(116.53,74.76)])
via('INH',(116.53,74.76))
