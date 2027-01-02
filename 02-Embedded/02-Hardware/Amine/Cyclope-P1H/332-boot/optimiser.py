from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
maps={
 ('V33',6):{(104.948623,80.048489):(104.867,79.966866),(105.071623,80.048489):(104.89,79.966866),(105.371623,79.748489):(105.304866,79.552),(105.498623,79.748489):(106.113511,79.552),(105.661123,79.748489):(106.31,79.748489)},
 ('ARM_N',6):{(105.128115,80.423361):(104.908,80.423361),(105.493543,80.057933):(105.471361,79.86),(106.977543,80.057933):(105.96,79.86),(107.007543,80.087933):(106.187933,80.087933)},
 ('ARM38',0):{(105.6,79.91):(105.6,79.72),(105.194206,80.315794):(105.194206,80.125794)},
 ('BOOT',2):{(105.646029,80.501029):(105.65,80.31),(105.611235,80.535823):(105.611235,80.348765)},
 ('BOOT',0):{(105.646029,80.501029):(105.65,80.31),(106.045,80.9):(106.24,80.9)}}
for t in tracks:
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n=='BOOT' and xy(t.GetPosition())==(105.646029,80.501029):
   t.SetPosition(pt(105.65,80.31));t.SetWidth(450000);print(n)
  continue
 changes=maps.get((n,t.GetLayer()),{})
 for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
  if a in changes:write(pt(*changes[a]))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H332')
b.BuildConnectivity();save(b)
