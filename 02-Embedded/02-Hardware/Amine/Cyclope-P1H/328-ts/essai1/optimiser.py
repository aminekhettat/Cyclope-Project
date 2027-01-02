from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
for t in tracks:
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n=='TS' and xy(t.GetPosition())==(110.92,64.436):
   t.SetPosition(pt(110.90,64.46));t.SetWidth(450000);print(n)
  continue
 if n=='BAT' and t.GetLayer()==6 and xy(t.GetStart())==(110.315932,64.934068):
  t.SetEnd(pt(110.54,64.934068))
  add(n,6,.28,(110.54,64.934068),(110.585932,64.98),(111.20,64.98),(111.245932,64.934068),(111.351566,64.934068))
 if n=='TS' and t.GetLayer()==6 and xy(t.GetStart())==(110.92,64.436):
  t.SetStart(pt(110.90,64.436))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H328')
b.BuildConnectivity();save(b)
