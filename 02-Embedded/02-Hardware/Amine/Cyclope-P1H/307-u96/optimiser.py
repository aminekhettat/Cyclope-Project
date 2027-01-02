from base import *
b=build()
shifts={(85.367667,73.25):(85.427667,73.19),(85.95,73.25):(85.96,73.19),(86.55,73.85):(86.62,73.85)}
for t in b.GetTracks():
 n=t.GetNetname()
 if n=='A_D6' and t.GetLayer()==6:
  for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
   if a in shifts:write(pt(*shifts[a]))
 if n=='RESETB':
  if isinstance(t,k.PCB_VIA):
   if xy(t.GetPosition())==(85.75,73.7):
    t.SetPosition(pt(85.75,73.65));t.SetWidth(450000)
  else:
   if xy(t.GetStart())==(85.75,73.7):t.SetStart(pt(85.75,73.65))
   if xy(t.GetEnd())==(85.75,73.7):t.SetEnd(pt(85.75,73.65))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H307')
b.BuildConnectivity();save(b)
