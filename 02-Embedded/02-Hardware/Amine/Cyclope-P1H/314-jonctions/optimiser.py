from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
for t in tracks:
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA) or t.GetLayer()!=0:continue
 if n=='VSYS':
  for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
   if a==(117.266964,72.266964):write(pt(117.25,72.266964))
   if a==(116.3,72.25):write(pt(116.316964,72.266964))
 if n=='ARM38':
  if xy(t.GetEnd())==(104.5913,78.14):t.SetEnd(pt(104.5913,78.29))
  if xy(t.GetStart())==(104.5913,78.14):
   t.SetStart(pt(104.5913 if xy(t.GetEnd())[0]<105 else 104.7413,78.29))
add('ARM38',0,.13,(104.5913,78.29),(104.7413,78.29))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H314')
b.BuildConnectivity();save(b)
