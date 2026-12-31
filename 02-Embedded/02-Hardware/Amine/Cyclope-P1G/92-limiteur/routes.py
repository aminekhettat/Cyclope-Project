for t in list(b.GetTracks()):
 if t.GetLayer()==k.B_Cu and t.GetNetname().endswith('/UV') and t.GetEnd()==xy(110.08,66.47):
  t.SetEnd(xy(109.965,66.47))
  c=k.PCB_TRACK(b);c.SetLayer(k.B_Cu);c.SetWidth(100000);c.SetNet(nets['UV']);c.SetStart(t.GetEnd());c.SetEnd(xy(110.08,66.355));b.Add(c)
# Relier explicitement la cathode au via, même en absence de remplissage.
c=k.PCB_TRACK(b);c.SetLayer(k.B_Cu);c.SetWidth(100000);c.SetNet(nets['GND'])
c.SetStart(xy(110.05,65.65));c.SetEnd(xy(110.05,65.945));b.Add(c)
