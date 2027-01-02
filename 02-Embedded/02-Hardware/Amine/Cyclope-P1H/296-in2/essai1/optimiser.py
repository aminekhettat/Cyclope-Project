from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(180000 if n=='V33' else 130000)
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  for net,X,Y,new in [('V33',107.921,79.984,(107.921,79.78)),('CLR2_N',107.9,80.9,(107.9,80.69)),('V33',111.05,80.9,(111.05,80.69)),('V33',115.125,80.854,(115.125,80.66))]:
   if net==n and abs(x-X)<.01 and abs(y-Y)<.01:t.SetPosition(pt(*new))
  continue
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
add('V33',6,(111.05,80.69),(115.125,80.69),(115.41,80.69),(117,79.1))
add('V33',0,(110.55,80.9),(110.84,80.9),(111.05,80.69))
add('V33',0,(114.95,80.7),(115.125,80.7),(115.375,80.95),(115.85,80.95))
add('ARM_N',6,(107.1,80.1),(107.27,80.27),(111.508332,80.27),(111.769332,80.009))
add('CLR2_N',6,(106.85,80.4),(107.14,80.69),(107.9,80.69))
add('CLR2_N',2,(107.9,80.69),(107.9,80.899999),(108.400001,81.4))
add('RUN',2,(106.55,81.65),(107.945,80.255),(108.05,80.255),(108.545,80.75),(109.75,80.75),(110.245,80.255),(111.445,80.255),(112.466,79.234))
add('SDA',6,(105.898913,81.467),(106.229913,81.136),(115.563999,81.136),(116.499999,80.2))
add('EN_CORE',6,(106.063003,81.673003),(106.318006,81.418),(119.792024,81.418),(120,81.210024))
add('GPIO13',6,(106.184133,81.897001),(106.381134,81.7),(120.35,81.7),(122.9,79.15))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H296')
b.BuildConnectivity();save(b)
