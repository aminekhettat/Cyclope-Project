from base import *
b=build()
d=b.FindFootprintByReference('D1')
assert xy(d.GetPosition())==(115.275,72.225)
pos=d.Reference().GetPosition()
d.Move(pt(0,-.18));d.Reference().SetPosition(pos)
points={(114.85,72.22497):(114.85,72.122),(115.443697,72.818666):(115.432,72.704),(115.75,72.818666):(115.75,72.704),(116.15,72.818666):(116.264666,72.704)}
label=b.FindFootprintByReference('R109').Reference()
label.SetPosition(pt(115.2,70.37))
found=[]
for t in b.GetTracks():
 if t.GetNetname()!='GND':continue
 if isinstance(t,k.PCB_VIA):
  if xy(t.GetPosition())==(115.403905,72.81184):
   t.SetPosition(pt(115.432,72.704));t.SetWidth(500000);found.append(t)
 elif t.GetLayer()==2:
  for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
   if a in points:write(pt(*points[a]))
assert len(found)==1
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H315')
b.BuildConnectivity();save(b)
