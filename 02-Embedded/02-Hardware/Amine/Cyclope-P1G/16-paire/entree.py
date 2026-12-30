for t in tracks:
 if t.GetNetname()=='USB_DM' and t.GetLayer()==k.B_Cu and min(xy(t.GetStart())[1],xy(t.GetEnd())[1])<72.7:b.Remove(t)
route('USB_DM',[(116,72.7),(116,71.6),(116.07,71.53),(116.07,69.62),(115.75,69.3),(114.75,69.3),(114.05,70)],k.B_Cu)
route('USB_DM',[(114.8,72.9),(115.4,72.3),(115.6,72.3),(116,72.7)],k.B_Cu)
