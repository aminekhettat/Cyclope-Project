import pcbnew as k
b=k.LoadBoard('../07-usb/KiCad/P1A.kicad_pcb')
def xy(v):return (v.x/1e6,v.y/1e6)
nets=['USB_DP','USB_DM','DP','DM']
if __name__=='__main__':
 for f in b.GetFootprints():
  for p in f.Pads():
   if p.GetNetname() in nets:print(f.GetReference(),p.GetNumber(),p.GetNetname(),xy(p.GetPosition()),f.GetValue())
 for t in b.GetTracks():
  if t.GetNetname() in nets:print(t.GetNetname(),t.GetLayerName(),(0 if isinstance(t,k.PCB_VIA) else t.GetWidth())/1e6,xy(t.GetStart()),xy(t.GetEnd()))
