from base import *
b=build()
mapping={'BAT':{(97.945,73.85):(97.905,73.89),(99.15,73.85):(99.22,73.89),(99.45,73.55):(99.56,73.55)},
 'GPIO44':{(99.25,74.1):(99.30,74.05),(99.25,72.95):(99.30,73.0)}}
for t in b.GetTracks():
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n=='SIO_C' and xy(t.GetPosition())==(98.801,73.35):
   t.SetPosition(pt(98.835,73.35));t.SetWidth(450000)
  continue
 if n in mapping:
  for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
   if a in mapping[n]:write(pt(*mapping[n][a]))
b.FindFootprintByReference('R21').Move(pt(0,-.02))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H319')
b.BuildConnectivity();save(b)
