from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
vias={'TS':(118.69685,64.98942,118.729,65.0),'PWRON':(119.554009,65.348948,119.554009,65.404)}
maps={
 ('EN_SENSE',0):{(120.49302,67.55493):(120.49302,67.59593),(120.59302,67.55493):(120.59302,67.59993),(119.94302,68.10493):(119.94302,68.11293),(120.94302,67.20493):(120.94302,67.24993)},
 ('PWROK',0):{(119.75,67.0):(119.744,67.006),(119.75,65.775239):(119.744,65.841239),(120.0,65.525239):(120.0,65.585239)},
 ('GND',0):{(119.127097,64.427097):(119.187,64.487),(119.127097,65.203362):(119.187,65.10625),(118.960821,65.369637):(118.960821,65.577456)},
 ('TS',0):{(118.700047,64.998774):(118.729,65.0),(118.5,65.198821):(118.5,65.229)},
 ('TS',6):{(118.700047,64.998774):(118.729,64.998774)},
 ('PWRON',2):{(119.45,65.15):(119.52,65.15),(118.5,64.2):(118.57,64.2),(119.45,65.25):(119.52,65.25)}}
for t in tracks:
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n in vias and xy(t.GetPosition())==vias[n][:2]:
   t.SetPosition(pt(*vias[n][2:]));t.SetWidth(450000);print(n)
  continue
 if n=='DOVDD' and t.GetLayer()==0 and xy(t.GetStart())==(116.834,63.8):
  t.SetEnd(pt(117.35,63.8))
  add(n,0,.13,(117.35,63.8),(117.4,63.75),(119.45,63.75),(119.5,63.8),(123.25,63.8));continue
 changes=maps.get((n,t.GetLayer()),{})
 for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
  if a in changes:write(pt(*changes[a]))
b.FindFootprintByReference('C1').Move(pt(0,-.035))
b.FindFootprintByReference('C27').Move(pt(-.004,.073))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H327')
b.BuildConnectivity();save(b)
