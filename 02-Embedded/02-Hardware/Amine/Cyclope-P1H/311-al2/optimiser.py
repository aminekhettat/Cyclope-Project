from base import *
b=build()
b.FindFootprintByReference('C20').Move(pt(0,-.061))
for t in b.GetTracks():
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n=='AL2' and xy(t.GetPosition())==(110.3,69.595):
   t.SetPosition(pt(110.294,69.572));t.SetWidth(450000)
  continue
 if n=='VSYS' and t.GetLayer()==0:
  for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
   if a in [(110.5,69.0),(110.8,69.3),(110.5,68.95),(111.15,68.3),(111.75,67.7)]:
    write(pt(a[0],a[1]-.061))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H311')
b.BuildConnectivity();save(b)
