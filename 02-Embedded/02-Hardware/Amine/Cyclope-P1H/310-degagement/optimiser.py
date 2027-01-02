from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  if n=='V33' and x==121.312067:t.SetPosition(pt(121.361,67.79998))
  if n=='GND' and abs(x-105.534)<.05 and abs(y-67.578)<.05:
   t.SetPosition(pt(105.579,67.574));t.SetWidth(450000)
  if n=='EN_SENSE' and abs(x-120.943)<.05 and abs(y-67.205)<.05:
   t.SetPosition(pt(120.9615,67.221));t.SetWidth(450000)
  continue
 if n=='EN_SENSE' and l==2:
  for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
   if a[1]<68 and a[0] in (121.489567,121.789567,121.739567):write(pt(a[0]+.052,a[1]))
  if x==121.789567 and y==67.655198:
   t.SetStart(pt(x,68.12))
   add(n,2,.13,(x+.052,y),(x+.052,68.068),(x,68.12))
 if n=='AL1' and l==2 and 105.5<x<106.9 and y<68.3:removed.append(t)
 if n=='AL1' and l==2 and 106.78<x<106.82 and u>107:
  removed.remove(t)
  t.SetStart(pt(106.881,68.25))
assert len(removed)==2,len(removed)
for t in removed:b.Delete(t)
add('AL1',2,.18,(105.107801,67.133956),(105.142757,67.099),(105.730,67.099))
add('AL1',2,.13,(105.730,67.099),(106.881,68.25))
b.FindFootprintByReference('C27').Move(pt(-.009,.008))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H310')
b.BuildConnectivity();save(b)
