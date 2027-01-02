from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
 if isinstance(t,k.PCB_VIA):
  if n=='CHGLED' and x>111:t.SetPosition(pt(113.17,65.675))
  if n=='VBUS' and abs(x-116.05)<.01 and y<66:t.SetPosition(pt(116.05,65.502))
  if n=='SCK' and abs(x-112.688)<.01 and y<66:t.SetPosition(pt(112.696,65.378))
  if n=='DOVDD' and abs(x-117.2)<.01 and y<64:removed.append(t);continue
  for net,X,Y,new in [('DOVDD',115.1,63.78,(114.758,63.985)),('DOVDD',117.2,63.78,(117.245,63.985)),('GND',116.15,63.78,(116.10,63.983)),('GND',106.7,63.78,(105.62,63.99)),('TS',110.9,64.25,(110.92,64.436)),('SDA',115.08,65.41,(115.30,65.50)),('BAT',117.22,64.72,(117.223953,64.723029))]:
   if net==n and abs(x-X)<.01 and abs(y-Y)<.01:t.SetPosition(pt(*new))
  continue
 if n=='IRQ' and l==0 and 115.6<=x<=115.65 and 65.65<=y<=65.7 or n=='GND' and l==0 and x==106.7 and y<65 or n=='BTN2' and l==2 and x==108 and y==64.2 or n=='DOVDD' and l==6 and min(x,u)>98 and max(x,u)<=110.25 and min(y,v)<64.22 or n=='VMID' and l==0 and y==65.15 or n=='IRQ' and l==0 and 113.95<=x<=115.6 and y<=65.3 or n=='DOVDD' and l==0 and x==117.3 and y<64:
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
b.FindFootprintByReference('C26').Move(pt(-.053,.166))
add('BTN2',2,.13,(104,64.2),(105,64.2),(105.25,64.45),(105.99,64.45),(106.24,64.2),(108,64.2))
add('DOVDD',6,.13,(98.25,64.15),(105.1,64.15),(105.36,64.41),(105.99,64.41),(106.2,64.2),(110.25,64.2))
add('GND',0,.18,(105.62,63.99),(106.03,64.4),(106.7,64.4))
add('VMID',0,.13,(116.5,65.15),(116.35,65.15),(115.70,64.5))
add('IRQ',0,.13,(112.55,63.65),(113.79,63.65),(114.47,64.33),(114.77,64.33),(115.765,65.325),(115.765,65.64),(115.65,65.755),(115.65,65.7))
b.FindFootprintByReference('TP19').Move(pt(-.18,0))
add('VRTC',6,.13,(105.15,63.575),(105.16,63.565),(120.68,63.565),(121.965,64.85))
add('CHGLED',2,.13,(105.844,63.484),(107.457002,63.484))
add('DOVDD',6,.26,(110.25,64.2),(110.518,63.932))
add('DOVDD',6,.30,(110.518,63.932),(114.758,63.932))
add('DOVDD',0,.13,(114.758,63.985),(115.177,63.566),(116.60,63.566),(116.834,63.8),(123.25,63.8))
add('GND',0,.18,(116.10,63.983),(116.267,64.15),(116.5175,64.15))
add('PWRON',2,.13,(113.9,64.2),(114.21,64.2),(114.60,64.59),(116.50,64.59),(116.89,64.2),(118,64.2))
add('TS',6,.13,(110.92,64.436),(111,64.436),(111.137,64.299),(114.445,64.299),(114.55,64.404),(114.932,64.404),(115.12,64.216),(115.79,64.216),(115.975,64.401),(116.325,64.401),(116.476,64.25),(117.45,64.25),(118.199993,64.999993))
add('BAT',6,.56,(109.5,65.75),(110.313,64.937))
add('BAT',6,.28,(110.313,64.937),(111.35,64.937))
add('BAT',6,.54,(111.35,64.937),(111.8,64.937))
add('BAT',6,.5,(111.8,64.937),(111.966,64.771),(114.24,64.771),(114.34,64.871),(115.126,64.871),(115.236,64.761),(115.68,64.761),(115.79,64.871),(116.4,64.871))
add('BAT',6,.48,(116.4,64.871),(116.55,64.871),(116.671,64.75),(116.8,64.75))
add('BAT',6,.38,(116.8,64.75),(117.2,64.75))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H298')
b.BuildConnectivity();save(b)
