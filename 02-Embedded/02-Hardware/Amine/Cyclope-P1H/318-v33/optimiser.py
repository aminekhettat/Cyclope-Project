from base import *
b=build()
for t in b.GetTracks():
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n=='V33' and xy(t.GetPosition())==(103.651123,78.530989):
   t.SetPosition(pt(103.6508,78.5094));t.SetWidth(450000)
  continue
 if n=='USB_DM' and t.GetLayer()==0:
  for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
   if a in [(104.08,78.105),(104.08,78.72),(103.85,78.95)]:write(pt(a[0]+.028,a[1]))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H318')
b.BuildConnectivity();save(b)
