from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
vias={'USB_DM':(90.347543,79.188327,90.376,79.395),'GND':(90.929405,79.22644,90.945,79.197)}
maps={
 ('USB_DM',0):{(91.55,79.13642):(91.55,79.104),(91.2,78.78642):(91.2,78.754),(90.747143,78.78642):(90.729,78.754)},
 ('USB_DM',2):{(90.35,79.2):(90.376,79.395),(90.15,79.4):(90.15,79.395),(89.85,79.4):(89.855,79.395)},
 ('HREF',6):{(91.409327,79.08408):(91.409327,79.031327),(90.823367,78.498119):(90.849743,78.471743)},
 ('USB_DP',2):{(91.369425,79.408702):(91.389,79.389127)}}
bends={
 ('USB_DM',0,90.747143,78.78642):[(90.729,78.754),(90.376,79.107),(90.376,79.395)],
 ('USB_DP',2,91.369425,77.880575):[(91.369425,77.880575),(91.369425,79.055425),(91.389,79.075),(91.389,79.389127)],
 ('USB_DP',2,91.078127,79.7):[(91.078127,79.7),(90.737,79.7),(90.6,79.837),(90.16,79.837),(90.023,79.7),(90,79.7)],
 ('VSYNC',6,91.225398,79.724354):[(91.225398,79.724354),(90.75,79.724354),(90.637354,79.837),(90.16,79.837),(90.047354,79.724354),(88.17498,79.724354)]}
for t in tracks:
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n in vias and xy(t.GetPosition())==vias[n][:2]:
   t.SetPosition(pt(*vias[n][2:]));t.SetWidth(450000);print(n)
  continue
 line=bends.get((n,t.GetLayer(),*xy(t.GetStart())))
 if line:
  if n=="USB_DM":line=line[::-1]
  t.SetStart(pt(*line[0]));t.SetEnd(pt(*line[1]))
  add(n,t.GetLayer(),.13,*line[1:]);continue
 changes=maps.get((n,t.GetLayer()),{})
 for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
  if a in changes:write(pt(*changes[a]))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H324')
b.BuildConnectivity();save(b)
