from base import *
b=build()
for t in b.GetTracks():
 if t.GetNetname()=='BAT' and t.GetLayer()==6:
  for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
   if a==(111.967566,64.768068):write(pt(111.970566,64.765068))
   if a==(114.241566,64.768068):write(pt(114.238566,64.765068))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H306')
b.BuildConnectivity();save(b)
