from base import *
b=build()
tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(130000)
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
def via(n,p):
 t=k.PCB_VIA(b);t.SetPosition(pt(*p));t.SetWidth(500000);t.SetDrill(200000);t.SetLayerPair(0,2);t.SetNet(b.FindNet(n));b.Add(t);keep.append(t)
run=(105.8,82.45);en=(106.35,82.38)
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  if 105<x<107 and y>82 and n in ['RUN','ESP_EN']:t.SetPosition(pt(*(run if n=='RUN' else en)))
  continue
 if (n=='GPIO12' and l==6 and max(y,v)>78.94 and min(x,u)<124 or
     n=='BOOT' and l==2 and max(y,v)>81 or
     n=='IO45_PD' and l==2 and max(y,v)>82.2 or
     n=='ESP_EN' and l==6 and max(y,v)>82.31 or
     n=='ESP_EN' and l==2 and min(x,u)>106 and max(y,v)>81.9 or
     n=='RUN' and l==6 and min(x,u)>97 and max(y,v)>82.7 or
     n=='RUN' and l==2 and min(x,u)>105 and max(y,v)>81.7 or
     n=='GPIO13' and l==6 and max(y,v)>81 or
     n=='EN_CORE' and l==6 and max(y,v)>81.3):
  removed.append(t)
for t in removed:b.Delete(t)
b.FindFootprintByReference('R28').Move(pt(0,-.17))
add('BOOT',2,(98.715,82),(98.715,82.22),(99.095,82.59),(103.970206,82.59),(105.610206,80.95))
add('IO45_PD',2,(99.65,82),(99.65,82.305),(101.195,82.305),(101.32,82.18),(103.4,82.18),(103.4,82.099994))
add('GPIO12',2,(96.634,82.866),(96.65,82.882),(105.93,82.882),(106.84,81.972),(123.04,81.972),(124.300411,80.711589))
via('GPIO12',(124.300411,80.711589))
add('GPIO12',6,(124.300411,80.711589),(124.300411,78.95))
add('RUN',6,(97.05,82.750001),(105.499999,82.750001),run)
add('RUN',2,run,(105.8,81.75),(105.7,81.65))
add('ESP_EN',6,(97.548999,82.3),(97.588999,82.34),(105.04,82.34),(105.37,82.01),(105.98,82.01),en)
add('ESP_EN',2,en,(107.04,81.69),(111.53,81.69),(114.879,78.341),(115.269332,78.341))
add('EN_CORE',6,(100.2,81),(100.79,81.59),(102.65,81.59),(102.81,81.75),(106.02,81.75),(106.16,81.61),(119.600024,81.61),(120,81.210024))
add('GPIO13',6,(97.9,80.8),(99.0,81.9),(102.5,81.9),(102.64,82.04),(106.18,82.04),(106.31,81.91),(120.14,81.91),(122.9,79.15))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H295')
b.BuildConnectivity();save(b)
