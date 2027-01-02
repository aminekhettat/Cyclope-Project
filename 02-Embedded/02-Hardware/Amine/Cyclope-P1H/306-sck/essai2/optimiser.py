from base import *
b=build()
vias=[v for v in b.GetTracks() if isinstance(v,k.PCB_VIA) and v.GetNetname()=='SCK' and xy(v.GetPosition())==(112.684015,65.370064)]
assert len(vias)==1
vias[0].SetPosition(pt(112.684015,65.373064))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H306')
b.BuildConnectivity();save(b)
