def ajuster(b,k):
 def pos(x,y):return k.VECTOR2I(79000000+x*50000,63000000+y*50000)
 b.FindFootprintByReference('TP42').SetPosition(pos(602,358))
 for t in list(b.GetTracks()):
  if t.GetNetname()=='GND' and t.GetLayer()==k.B_Cu and t.GetStart()==pos(582,44):b.Remove(t)
  elif t.GetNetname()=='GND' and t.GetLayer()==k.B_Cu and t.GetStart()==pos(582,27):t.SetEnd(pos(582,20))
 v=k.PCB_VIA(b);v.SetPosition(pos(582,20));v.SetWidth(300000);v.SetDrill(150000)
 v.SetLayerPair(k.F_Cu,k.B_Cu);v.SetNet(b.FindNet('GND'));b.Add(v)
