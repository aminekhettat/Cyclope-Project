from base import *
b=build()
maps={
 ('EN_CORE',6):{(95.95599,77.390928):(96.012,77.390928),(96.114082,77.54902):(96.170092,77.54902)},
 ('ESP_EN',0):{(94.316434,75.754207):(94.316434,75.720207),(96.25,77.687772):(96.25,77.653772),(96.25,77.974131):(96.25,78.022),(95.817114,78.407017):(95.864983,78.407017)}}
for t in b.GetTracks():
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n=='MCLK_ESP' and xy(t.GetPosition())==(95.779596,77.809938):
   t.SetPosition(pt(95.804,77.835));t.SetWidth(450000);print(n)
  continue
 changes=maps.get((n,t.GetLayer()),{})
 for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
  if a in changes:write(pt(*changes[a]))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H325')
b.BuildConnectivity();save(b)
