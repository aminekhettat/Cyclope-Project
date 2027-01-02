from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
b.FindFootprintByReference('R10').Move(pt(-.023,0))
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  if n=='RESETB' and x==108.67448:t.SetPosition(pt(108.65,y))
  if n=='RESETB' and x==119.789686:t.SetPosition(pt(119.801,77.862))
  continue
 if n=='ESP_EN' and l==2 and x==120.500088:
  t.SetEnd(pt(116.51,78.333))
  t.SetStart(pt(120.50682,78.333))
  add(n,l,.13,(116.51,78.333),(116.503268,78.339732),(u,v))
  continue
 def change(a,c):
  if n=='V33' and l==6 and a==109.899998:return (109.886,c+.013998)
  if n=='FB' and a==109.93002:return (109.911,c-.01902 if c<75.5 else c+.01902)
  if n=='ESP_EN' and a==120.500088:return (120.50682,78.333)
  if n=='SDA' and a==120.07994:return (120.08994,c-.01)
  return (a,c)
 t.SetStart(pt(*change(x,y)));t.SetEnd(pt(*change(u,v)))
add('SDA',0,.13,(121.02994,74.6),(121.02994,74.7))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H303')
b.BuildConnectivity();save(b)
