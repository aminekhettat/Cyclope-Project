from base import *
b=build()
maps={
 ('EN_CORE',6):{(95.95599,77.390928):(96.012,77.390928),(96.114082,77.54902):(96.170092,77.54902)},
 ('ESP_EN',0):{(96.25,77.687772):(96.242,77.657),(96.25,77.974131):(96.242,78.030),(95.817114,78.407017):(95.864983,78.407017)}}
for t in list(b.GetTracks()):
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n=='MCLK_ESP' and xy(t.GetPosition())==(95.779596,77.809938):
   t.SetPosition(pt(95.801,77.841));t.SetWidth(450000);print(n)
  continue
 if n=='ESP_EN' and xy(t.GetStart())==(94.316434,75.754207):
  t.SetEnd(pt(95.66,77.097773))
  q=k.PCB_TRACK(b);q.SetNet(t.GetNet());q.SetLayer(0);q.SetWidth(t.GetWidth());q.SetStart(t.GetEnd());q.SetEnd(pt(95.682773,77.097773));b.Add(q)
  a=k.PCB_TRACK(b);a.SetNet(t.GetNet());a.SetLayer(0);a.SetWidth(t.GetWidth());a.SetStart(q.GetEnd());a.SetEnd(pt(96.242,77.657));b.Add(a);continue
 changes=maps.get((n,t.GetLayer()),{})
 for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
  if a in changes:write(pt(*changes[a]))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H325')
b.BuildConnectivity();save(b)
