from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  if n=='GND' and x==97.664493:t.SetPosition(pt(97.70,74.98))
  continue
 if n=='BAT' and l==2 and min(x,u)>=95.15 and max(x,u)<=99.15:removed.append(t)
assert len(removed)==8,len(removed)
for t in removed:b.Delete(t)
b.FindFootprintByReference('TP1').Move(pt(-.07,.19))
add('BAT',2,.54,(95.15,74.65),(95.235,74.65),(95.58,74.305))
add('BAT',2,.46,(95.58,74.305),(97.545,74.305))
add('BAT',2,.48,(97.545,74.305),(98,73.85))
add('BAT',2,.28,(98,73.85),(99.15,73.85))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H302')
b.BuildConnectivity();save(b)
