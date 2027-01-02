from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
vias={'GND':(116.12,63.98403,116.158,64.006),'VBUS':(116.145,65.497,116.145,65.543)}
maps={
 ('CC2',2):{(116.588,65.7):(116.588,65.75),(116.125897,66.162103):(116.125897,66.212103),(116.0,66.162103):(116.0,66.212103)},
 ('GND',0):{(116.12,63.98403):(116.158,64.006),(116.287,64.15103):(116.30303,64.15103)},
 ('VBUS',0):{(116.145,65.497):(116.145,65.543)},
 ('VBUS',2):{(116.145,65.497):(116.145,65.543),(115.5,66.142):(115.5,66.188)},
 ('TS',6):{(116.322051,64.403048):(116.35,64.447),(116.476,64.249099):(116.547901,64.249099)},
 ('BAT',6):{(116.401566,64.868068):(116.401566,64.913),(116.551566,64.868068):(116.535,64.913),(116.672566,64.747068):(116.700932,64.747068)}}
for t in tracks:
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n in vias and xy(t.GetPosition())==vias[n][:2]:
   t.SetPosition(pt(*vias[n][2:]));t.SetWidth(450000);print(n)
  continue
 if n=='BAT' and t.GetLayer()==6 and xy(t.GetStart())==(115.119796,64.868068):
  t.SetEnd(pt(115.7,64.868068))
  add(n,6,.5,(115.7,64.868068),(115.744932,64.913),(116.401566,64.913));continue
 if n=='TS' and t.GetLayer()==6 and xy(t.GetStart())==(115.032856,64.403048):
  t.SetEnd(pt(115.88,64.403048))
  add(n,6,.13,(115.88,64.403048),(115.923952,64.447),(116.35,64.447));continue
 changes=maps.get((n,t.GetLayer()),{})
 for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
  if a in changes:write(pt(*changes[a]))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H326')
b.BuildConnectivity();save(b)
