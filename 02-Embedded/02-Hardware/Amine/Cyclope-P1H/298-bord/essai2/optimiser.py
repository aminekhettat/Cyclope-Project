from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  if n=='SCK' and abs(x-112.688)<.01 and y<66:t.SetPosition(pt(112.675,65.39))
  if n=='VSYS' and abs(x-116.984)<.01 and y<66:t.SetPosition(pt(116.93,65.47))
  for net,X,Y,new in [('DOVDD',115.1,63.78,(114.81,63.985)),('DOVDD',117.2,63.78,(117.245,63.985)),('GND',116.15,63.78,(116.15,63.985)),('GND',106.7,63.78,(105.62,63.99)),('TS',110.9,64.25,(110.92,64.436)),('SDA',115.08,65.41,(115.175,65.43)),('BAT',117.22,64.72,(117.355,64.85))]:
   if net==n and abs(x-X)<.01 and abs(y-Y)<.01:t.SetPosition(pt(*new))
  continue
 if n=='GND' and l==0 and x==106.7 and y<65 or n=='BTN2' and l==2 and x==108 and y==64.2 or n=='DOVDD' and l==6 and min(x,u)>98 and max(x,u)<=110.25 and min(y,v)<64.22 or n=='VMID' and l==0 and y==65.15 or n=='VSYS' and l==6 and x==117.1:
  removed.append(t);continue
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
b.FindFootprintByReference('C26').Move(pt(0,.166))
add('BTN2',2,.13,(104,64.2),(105,64.2),(105.25,64.45),(105.99,64.45),(106.24,64.2),(108,64.2))
add('DOVDD',6,.13,(98.25,64.15),(105.1,64.15),(105.36,64.41),(105.99,64.41),(106.2,64.2),(110.25,64.2))
add('GND',0,.18,(105.62,63.99),(106.03,64.4),(106.7,64.4))
add('VMID',0,.13,(116.5,65.15),(116.32,65.15),(115.67,64.5))
add('VSYS',6,.24,(116.93,65.47),(117.736934,65.47),(117.953467,65.253467))
add('VRTC',6,.13,(105.15,63.575),(105.16,63.565),(120.68,63.565),(121.965,64.85))
add('CHGLED',2,.13,(105.844,63.484),(107.457002,63.484))
add('DOVDD',6,.26,(110.25,64.2),(110.518,63.932))
add('DOVDD',6,.30,(110.518,63.932),(114.81,63.932))
add('DOVDD',2,.38,(114.81,63.985),(115.50,63.986))
add('DOVDD',2,.13,(115.50,63.986),(115.917,63.568),(116.383,63.568),(116.80,63.986))
add('DOVDD',2,.38,(116.80,63.986),(117.245,63.985))
add('DOVDD',0,.13,(117.245,63.985),(117.431,63.8),(117.3,63.8))
add('GND',0,.18,(116.15,63.985),(116.314,64.15),(116.5175,64.15))
add('PWRON',2,.13,(113.9,64.2),(114.21,64.2),(114.64,64.63),(117.26,64.63),(117.69,64.2),(118,64.2))
add('TS',6,.13,(110.92,64.436),(111.02,64.436),(111.156,64.30),(114.41,64.30),(114.513,64.403),(115.08,64.403),(115.19,64.293),(115.77,64.293),(115.88,64.403),(116.395,64.403),(116.51,64.288),(116.905,64.288),(117.02,64.403),(117.603,64.403),(118.199993,64.999993))
add('BAT',6,.56,(109.5,65.75),(110.315,64.935))
add('BAT',6,.28,(110.315,64.935),(111.35,64.935))
add('BAT',6,.54,(111.35,64.935),(111.8,64.935))
add('BAT',6,.5,(111.8,64.935),(111.965,64.77),(114.26,64.77),(114.363,64.873),(114.90,64.873),(115.006,64.767),(115.73,64.767),(115.834,64.871),(116.4,64.871))
add('BAT',6,.48,(116.4,64.871),(116.59,64.871),(116.684,64.777),(116.8,64.777))
add('BAT',6,.38,(116.8,64.777),(117.1,64.777),(117.173,64.85),(117.355,64.85))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H298')
b.BuildConnectivity();save(b)
