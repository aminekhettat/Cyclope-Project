from base import *
b=build()
for t in b.GetTracks():
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n=='REQ_IO' and xy(t.GetPosition())==(93.169573,80.863543):
   t.SetPosition(pt(93.222,80.835));t.SetWidth(450000)
  continue
 if n=='VSYNC' and t.GetLayer()==0:
  for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
   if a==(92.92547,80.005781):write(pt(93.02047,80.005781))
   if a==(94.25,81.330311):write(pt(94.25,81.235311))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H317')
b.BuildConnectivity();save(b)
