from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(180000 if n=='V33' else 130000)
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  if n=='V33' and x==111.05 and y==80.9:removed.append(t);continue
  for net,X,Y,new in [('V33',107.921,79.984,(107.91,79.78)),('CLR2_N',107.9,80.9,(107.925,80.72)),('V33',111.05,80.9,(111.05,80.69)),('V33',115.125,80.854,(115.125,80.66))]:
   if net==n and abs(x-X)<.01 and abs(y-Y)<.01:t.SetPosition(pt(*new))
  continue
 if n=='GATE_PWDN' and l==0 and 108.3<x<108.6 and y>=79.249 and y<=79.95:removed.append(t);continue
 if n=='V33' and l==0 and x==115.85 and y==80.95:removed.append(t);continue
 if n=='PG_MR' and l==0 and max(y,v)>80.5:removed.append(t);continue
 if n=='V33' and l in (2,6) and x==107.7 and u==107.95:removed.append(t);continue
 if n=='V33' and l==6 and x==107.95 and y==80:removed.append(t);continue
 if (n=='V33' and l==6 and min(x,u)>111 and max(y,v)>80.8 or
     n=='V33' and l==0 and min(x,u)>110 and max(y,v)>80.8 and min(x,u)<115.2 or
     n=='ARM_N' and l==6 and min(x,u)>=107.1 and min(x,u)<111.7 or
     n=='CLR2_N' and l==6 and min(x,u)>=106.85 and max(y,v)>80.5 or
     n=='CLR2_N' and l==2 and min(x,u)>107.8 and min(x,u)<108 and max(y,v)>81 or
     n=='RUN' and l==2 and min(x,u)>=106.55 and max(y,v)>80.4 or
     n=='GPIO13' and l==6 and min(x,u)>106 and max(y,v)>81 or
     n=='SDA' and l==6 and min(x,u)>105.8 and max(y,v)>81 or
     n=='EN_CORE' and l==6 and min(x,u)>106 and max(y,v)>81.3):
  removed.append(t)
for t in removed:b.Delete(t)
add('V33',6,(115.125,80.69),(115.41,80.69),(117,79.1))
r=b.FindFootprintByReference('R11')
r.Rotate(r.GetPosition(),k.EDA_ANGLE(180,k.DEGREES_T))
r.Reference().Rotate(r.GetPosition(),k.EDA_ANGLE(180,k.DEGREES_T))
b.FindFootprintByReference('C11').Move(pt(0,-.143))
b.FindFootprintByReference('C112').Move(pt(-.044,-.032))
add('GATE_PWDN',0,(107.901,78.8),(108.41,79.309),(108.41,79.86),(108.5,79.95))
add('PG_MR',0,(111.5,80.45),(111.5,80.6),(111.155,80.945),(110.515,80.945))
add('V33',0,(109.495,80.945),(109.495,81.165),(109.895,81.565),(112.535,81.565),(113.465,80.635))
add('V33',2,(107.7,79.75),(107.91,79.75))
add('V33',0,(114.95,80.7),(115.125,80.7),(115.375,80.95),(115.85,80.95))
add('ARM_N',6,(107.1,80.1),(107.27,80.27),(109.75,80.27),(109.95,80.47),(111.308332,80.47),(111.769332,80.009))
add('CLR2_N',6,(106.85,80.4),(107.17,80.72),(107.925,80.72))
add('CLR2_N',2,(107.925,80.72),(107.925,80.924999),(108.400001,81.4))
add('RUN',2,(106.55,81.65),(106.55,81.50),(107.78,80.27),(108.07,80.27),(108.55,80.75),(109.75,80.75),(110.034,80.466),(111.234,80.466),(112.466,79.234))
add('SDA',6,(105.898913,81.467),(106.229913,81.136),(115.563999,81.136),(116.499999,80.2))
add('EN_CORE',6,(106.063003,81.673003),(106.318006,81.418),(119.792024,81.418),(120,81.210024))
add('GPIO13',6,(106.184133,81.897001),(106.381134,81.7),(120.35,81.7),(122.9,79.15))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H296')
b.BuildConnectivity();save(b)
