from base import *
b=build()
d=b.FindFootprintByReference('D1')
assert xy(d.GetPosition())==(115.275,72.225),xy(d.GetPosition())
d.Move(pt(0,-.2))
found=[]
for t in b.GetTracks():
 if t.GetNetname()!='GND':continue
 if isinstance(t,k.PCB_VIA) and xy(t.GetPosition())==(115.403905,72.81184):
  t.SetPosition(pt(115.432,72.704));t.SetWidth(500000);found.append(t)
assert len(found)==1
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H315')
b.BuildConnectivity();save(b)
