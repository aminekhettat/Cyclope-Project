from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(180000 if n=='V33' else 130000)
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  if n=='BOOT' and x>105 and y>80:t.SetPosition(pt(105.645,80.50))
  if n=='SCK' and abs(x-105.07)<.01:t.SetPosition(pt(105.016,79.48))
  continue
 if n=='ARM38' and l==2 and 104.4<x<105.7 and max(y,v)==79.1:removed.append(t);continue
 if n=='ARM38' and l==0 and x==104.65 and y in [77.7,79.25]:removed.append(t);continue
 if (n=='V33' and l==6 and min(x,u)>=104.95 and max(x,u)<105.66 and max(y,v)>79.8 or
     n=='V33' and l==2 and min(x,u)>=105.7 and max(x,u)<106.6 and max(y,v)>80 or
     n=='ARM_N' and l==6 and min(x,u)>=104.755 and min(x,u)<107.1 and min(y,v)>=80 or
     n=='ARM38' and l==0 and min(x,u)>=104.65 and max(x,u)<=105.6 and min(y,v)>=78.5 and max(y,v)<=80.55 or
     n=='CLR2_N' and l==6 and min(x,u)>=104.42 and min(x,u)<106.55 and max(y,v)>81 or
     n=='BOOT' and l==0 and x<106 and y>80.5 or
     n=='SCK' and l in [2,0] and x>=104.65 and abs(y-79.52)<.02 or
     n=='SCK' and l==6 and min(x,u)>105 and max(y,v)>79.48 or
     n=='SDA' and l==6 and min(x,u)>103.6 and max(y,v)>81.2 or
     n=='EN_CORE' and l==6 and max(y,v)>81.3 and min(x,u)<106.3 or
     n in ['GPIO12','GPIO13'] and l==6 and max(y,v)>81 and min(x,u)<106.37 or
     n=='ESP_EN' and l==6 and max(y,v)>82.31 and min(x,u)<105.39 or
     n=='RUN' and l==6 and min(x,u)>97 and max(y,v)>82.7):
  removed.append(t)
for t in removed:b.Delete(t)
b.FindFootprintByReference('R13').Move(pt(-.03,-.28))
b.FindFootprintByReference('R113').Move(pt(.05,-.035))
add('ARM38',2,(104.4,79.1),(104.437,79.063),(105.487,79.063),(105.65,78.9))
add('V33',6,(104.95,80.05),(105.073,80.05),(105.373,79.75),(105.5,79.75))
add('V33',2,(105.65,79.8),(106.55,79.8))
add('ARM_N',6,(104.755,80.425),(105.131,80.425),(105.486,80.07),(106.97,80.07),(107,80.1),(107.1,80.1))
add('ARM38',0,(104.65,77.7),(104.575,77.775),(104.575,78.14),(105.6,79.165),(105.6,79.91),(105.194206,80.315794),(105.194206,80.55))
add('ARM38',0,(104.575,78.14),(104.575,79.325),(103.78,80.12))
add('CLR2_N',6,(104.427003,80.5),(104.844003,80.917),(105.835,80.917),(106.352,80.4),(106.568519,80.4))
add('BOOT',0,(105.645,80.50),(106.045,80.9),(106.45,80.9))
add('BOOT',2,(105.610206,80.77),(105.610206,80.534794),(105.645,80.5))
add('SCK',0,(105.016,79.48),(104.8,79.696),(104.8,79.79))
add('SCK',2,(105.016,79.48),(104.65,79.846),(104.65,79.94))
add('SCK',6,(105.1,78.447394),(105.1,79.396),(105.016,79.48))
add('SDA',6,(103.651997,81.3),(103.818997,81.467),(104.56,81.467),(104.827,81.2),(105.98,81.2),(106.044,81.136),(106.229913,81.136))
add('EN_CORE',6,(100.2,81),(100.79,81.59),(102.65,81.59),(102.81,81.75),(104.677,81.75),(104.945,81.482),(106.1,81.482),(106.164,81.418),(106.318006,81.418))
add('GPIO13',6,(97.9,80.8),(99,81.9),(102.5,81.9),(102.632,82.032),(104.795,82.032),(105.063,81.764),(106.22,81.764),(106.284,81.7),(106.381134,81.7))
add('GPIO12',6,(97.4,81.093249),(98.490751,82.184),(102.36,82.184),(102.49,82.314),(104.913,82.314),(105.181,82.046),(106.370753,82.046),(106.432753,81.984))
add('ESP_EN',6,(97.548999,82.3),(97.718999,82.47),(102.22,82.47),(102.346,82.596),(105.031,82.596),(105.292999,82.334001),(105.397,82.334001))
add('RUN',6,(97.05,82.750001),(102.1,82.750001),(102.227999,82.878),(105.16,82.878),(105.287999,82.750001),(105.8,82.750001))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H297')
b.BuildConnectivity();save(b)
