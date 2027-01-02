from base import *
b=build()
vias={'AL1':(117.70401,71.657127,117.704,71.705),'AL2':(118.316853,71.699838,118.31,71.735)}
maps={
 ('USB5',2):{(118.75,72.45):(118.93,72.45),(118.6,72.6):(118.78,72.6),(118.6,72.85):(118.78,72.85),(118.15,73.3):(118.33,73.3)},
 ('GND',2):{(117.35,71.918666):(117.292666,71.918666),(117.640036,72.208702):(117.582702,72.208702),(118.6,72.008702):(118.635,72.084),(118.65,72.008702):(118.675,72.084),(118.8,71.858702):(118.8,71.959),(118.2,72.408702):(118.310298,72.408702)},
 ('VSYS',0):{(117.25,71.5):(117.21,71.53),(117.3,71.45):(117.3,71.44),(117.25,71.95):(117.21,71.95),(117.25,72.266964):(117.21,72.266964)}}
for t in b.GetTracks():
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n in vias and xy(t.GetPosition())==vias[n][:2]:t.SetPosition(pt(*vias[n][2:]));t.SetWidth(450000);print(n)
  continue
 changes=maps.get((n,t.GetLayer()),{})
 for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
  if a in changes:write(pt(*changes[a]))
b.FindFootprintByReference('D3').Move(pt(0,.04))
b.FindFootprintByReference('D5').Move(pt(.18,0))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H321')
b.BuildConnectivity();save(b)
