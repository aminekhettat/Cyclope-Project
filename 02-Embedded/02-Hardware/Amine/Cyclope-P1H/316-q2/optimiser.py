from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
b.FindFootprintByReference('TP29').Move(pt(-.048,0))
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  if n=='Q2' and x==98.48842:t.SetPosition(pt(98.429,77.843));t.SetWidth(450000)
  if n=='REQ_IO' and x==97.604083:t.SetPosition(pt(97.58,78.19))
  continue
 if n=='SIO_D' and l==6:
  if x==98.06941 and y==77.55206:t.SetStart(pt(97.89,77.37265))
  if x==98.06941 and y==79.40206:t.SetEnd(pt(98.06941,78.134))
add('SIO_D',6,.13,(97.89,77.37265),(97.89,77.695),(98.06941,78.134))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H316')
b.BuildConnectivity();save(b)
