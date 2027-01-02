from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  for net,X,Y,new in [('DOVDD',115.1,63.78,(115.05,63.986)),('DOVDD',117.2,63.78,(117.245,63.986)),('GND',116.15,63.78,(116.15,63.986)),('GND',106.7,63.78,(106.7,63.986)),('TS',110.9,64.25,(110.92,64.46)),('SDA',115.08,65.41,(115.105,65.5)),('BAT',117.22,64.72,(117.22,64.89))]:
   if net==n and abs(x-X)<.01 and abs(y-Y)<.01:t.SetPosition(pt(*new))
  continue
 if (n=='VRTC' and l==6 and min(x,u)>105 and min(y,v)<63.58 or
     n=='DOVDD' and l==6 and min(x,u)>=110.25 and min(y,v)<64.1 or
     n=='DOVDD' and l==2 and min(x,u)>115 and max(x,u)<118 and min(y,v)<64.3 or
     n=='DOVDD' and l==0 and min(x,u)>=117.2 and max(x,u)<117.31 and min(y,v)<64 or
     n=='GND' and l==0 and 116<x<117 and y<64 or
     n=='CHGLED' and l==2 and min(x,u)>105.84 and max(x,u)<107.46 and min(y,v)<63.47 or
     n=='BAT' and l==6 and min(x,u)>=109.5 and min(y,v)<65 or
     n=='PWRON' and l==2 and min(x,u)>=113.9 and max(x,u)<=118 and min(y,v)<64.7 or
     n=='TS' and l==6 and min(x,u)>110 and min(y,v)<64.5 or
     n=='TS' and l==2 and x==110.9 and y<64.4):
  removed.append(t)
for t in removed:b.Delete(t)
b.FindFootprintByReference('C26').Move(pt(0,.15))
add('VRTC',6,.13,(105.15,63.575),(105.16,63.565),(120.68,63.565),(121.965,64.85))
add('CHGLED',2,.13,(105.844,63.484),(107.457002,63.484))
add('DOVDD',6,.26,(110.25,64.2),(110.495,63.955))
add('DOVDD',6,.30,(110.495,63.955),(115.05,63.955))
add('DOVDD',2,.38,(115.05,63.986),(115.50,63.986))
add('DOVDD',2,.13,(115.50,63.986),(115.91,63.576),(116.39,63.576),(116.80,63.986))
add('DOVDD',2,.38,(116.80,63.986),(117.245,63.986))
add('DOVDD',0,.13,(117.245,63.986),(117.431,63.8),(117.3,63.8))
add('GND',0,.18,(116.15,63.986),(116.314,64.15),(116.5175,64.15))
add('PWRON',2,.13,(113.9,64.2),(114.45,64.2),(114.88,64.63),(116.72,64.63),(117.15,64.2),(118,64.2))
add('TS',6,.13,(110.92,64.46),(111.25,64.46),(111.307,64.403),(117.603,64.403),(118.199993,64.999993))
add('BAT',6,.56,(109.5,65.75),(110.335,64.915))
add('BAT',6,.28,(110.335,64.915),(111.35,64.915))
add('BAT',6,.54,(111.35,64.915),(111.8,64.915))
add('BAT',6,.5,(111.8,64.915),(112.7,64.915),(112.745,64.87),(116.4,64.87))
add('BAT',6,.48,(116.4,64.87),(116.8,64.87))
add('BAT',6,.38,(116.8,64.87),(117.22,64.87))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H298')
b.BuildConnectivity();save(b)
