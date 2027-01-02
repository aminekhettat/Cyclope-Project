from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
def via(n,x,y):
 t=k.PCB_VIA(b);t.SetPosition(pt(x,y));t.SetWidth(400000);t.SetDrill(200000);t.SetLayerPair(0,2);t.SetNet(b.FindNet(n));b.Add(t);keep.append(t)
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  for net,X,Y,new in [('AL1',87.91,63.81,(88.11,64.30)),('GND',89.2,63.79,(89.49,63.785)),('ESP_EN',92.99,64.22,(93.05,64.75)),('V33',92.81,64.88,(92.82,65.32))]:
   if net==n and abs(x-X)<.01 and abs(y-Y)<.01:t.SetPosition(pt(*new))
  continue
 if (n=='VRTC' and l==6 and min(x,u)>=82.075 and min(y,v)<64 or
     n=='CHGLED' and l==2 and min(y,v)<63.7 and max(x,u)>78 or
     n=='GND' and l==0 and x==89.2 and y<65 or
     n=='AL1' and l==0 and x>87 and y<64 or
     n=='AL1' and l==6 and min(x,u)<94 and min(y,v)<64.4 or
     n=='DOVDD' and l==2 and x==90 and y==64.3 or
     n=='ESP_EN' and l==6 and min(x,u)<93 and max(y,v)<65.2 or
     n=='ESP_EN' and l==0 and x>92 and x<93 and y<65 or
     n=='V33' and l==2 and x==92.2 and y<65 or
     n=='DOVDD' and l==6 and min(x,u)>=98.25 and max(x,u)<=110.25 and min(y,v)<64.42 or
     n=='IRQ' and l==0 and min(x,u)>=107.75 and min(x,u)<109 and min(y,v)<63.7):
  removed.append(t)
for t in removed:b.Delete(t)
via('CHGLED',82.98,63.77);via('CHGLED',108.86,63.705)
add('CHGLED',2,.13,(77.88,63.575),(82.785,63.575),(82.98,63.77))
add('CHGLED',6,.13,(82.98,63.77),(83.184,63.566),(88.625,63.566),(89.267,64.208),(91.30,64.208),(91.942,63.566),(108.721,63.566),(108.86,63.705))
add('CHGLED',2,.13,(108.86,63.705),(108.99,63.575),(111.425,63.575),(111.8,63.95))
add('VRTC',6,.13,(82.075,64.974999),(83.200999,63.849),(88.50,63.849),(89.15,64.499),(91.417,64.499),(92.067,63.849),(104.82,63.849),(105.392,64.421),(105.88,64.421),(106.452,63.849),(108.39,63.849),(108.67,64.129),(109.08,64.129),(109.644,63.565),(120.681001,63.565))
add('GND',0,.18,(89.2,64.4),(89.49,64.11),(89.49,63.785))
add('AL1',0,.18,(86.75,63.85),(87.66,63.85),(88.11,64.3))
add('AL1',6,.24,(88.11,64.30),(88.659,64.849),(91.54,64.849))
add('AL1',6,.42,(91.54,64.849),(92.1,64.289))
add('AL1',6,.24,(92.1,64.289),(92.19,64.199),(93.747999,64.199),(93.948999,64.4))
add('DOVDD',2,.18,(87.5,64.3),(87.5,64.54),(87.74,64.78),(88.5,64.78),(88.98,64.3),(90,64.3))
add('ESP_EN',6,.13,(88.152498,65.061749),(88.300749,65.21),(91.75,65.21),(92.21,64.75),(93.05,64.75))
add('ESP_EN',0,.13,(93.05,64.75),(94.055991,65.755991),(94.299913,65.755991))
add('V33',2,.18,(92.2,64.8),(92.30,64.8),(92.82,65.32))
add('DOVDD',6,.13,(98.25,64.15),(104.69,64.15),(105.25,64.71),(106.0,64.71),(106.56,64.15),(108.29,64.15),(108.565,64.425),(109.32,64.425),(109.545,64.2),(110.25,64.2))
add('IRQ',0,.13,(107.75,64.8),(108.32,64.23),(108.94,64.23),(109.57,63.6),(112.5,63.6))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H299')
b.BuildConnectivity();save(b)
