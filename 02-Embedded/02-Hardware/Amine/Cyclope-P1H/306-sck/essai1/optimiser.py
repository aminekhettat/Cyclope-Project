from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
b.FindFootprintByReference('C2').Move(pt(-.105,0))
b.FindFootprintByReference('C25').Move(pt(0,.134))
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  for net,X,Y,new in [('SCK',112.684,65.37,(112.64,65.399)),('CHGLED',113.15,65.675,(113.12,65.773)),('GND',112.608,66.012,(112.56,66.012)),('PWDN',112.021,65.935,(111.984,65.935))]:
   if net==n and abs(x-X)<.003 and abs(y-Y)<.003:
    t.SetPosition(pt(*new))
    if n in ('SCK','CHGLED'):t.SetWidth(450000)
  continue
 if n=='GND' and l==0 and 112.24<x<112.9 and 65.2<y<66.4:removed.append(t)
 if n=='GND' and l==2 and (x,y) in [(113.75,65.75),(113.35,66.15),(112.9,66.15)]:removed.append(t)
 if n=='CHGLED' and l==2 and x==113.1435:t.SetEnd(pt(x,65.773))
for t in removed:b.Delete(t)
add('GND',0,.16,(112.16,65.23),(112.16,65.60),(112.56,66))
add('GND',0,.18,(112.56,66),(112.56,66.13),(112.86,66.43),(113.20,66.43))
add('GND',2,.18,(113.75,65.75),(113.265,66.235),(112.985,66.235),(112.7,65.95))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H306')
b.BuildConnectivity();save(b)
