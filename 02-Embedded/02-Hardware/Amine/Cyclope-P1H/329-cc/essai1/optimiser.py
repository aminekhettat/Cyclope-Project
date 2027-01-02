from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
vias={'CC2':(111.482037,66.011687,111.422,66.016),'PWDN':(112.031624,65.961973,112.027,65.968)}
maps={
 ('GND',0):{(112.263813,65.575867):(112.263813,65.557),(112.263813,65.558367):(112.263813,65.54),(112.596312,65.908366):(112.596312,65.889499),(112.613813,65.908366):(112.613813,65.889499)},
 ('GND',2):{(112.673704,65.971267):(112.673704,65.995267),(111.723704,66.921267):(111.747704,66.921267),(112.852437,66.15):(112.828437,66.15)},
 ('VSYS',0):{(110.9,66.099999):(110.86,66.15),(111.8,67.0):(111.71,67.0)},
 ('SCK',6):{(111.40869,65.492465):(111.31369,65.492465),(111.35869,65.542465):(111.26369,65.542465)}}
for t in tracks:
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n in vias and xy(t.GetPosition())==vias[n][:2]:
   t.SetPosition(pt(*vias[n][2:]));t.SetWidth(450000);print(n)
  continue
 if n=='SCK' and t.GetLayer()==6 and xy(t.GetStart())==(111.35869,65.542465):
  t.SetStart(pt(111.26369,65.542465));t.SetEnd(pt(110.97,65.836155))
  add(n,6,.13,(110.97,65.836155),(110.97,65.931155),(109.65869,67.242465));continue
 changes=maps.get((n,t.GetLayer()),{})
 for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
  if a in changes:write(pt(*changes[a]))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H329')
b.BuildConnectivity();save(b)
