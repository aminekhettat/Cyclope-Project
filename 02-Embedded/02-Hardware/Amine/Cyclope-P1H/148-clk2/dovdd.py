"""Extraction simplifiée du réseau résistif des rails caméra à partir du cuivre KiCad."""
import csv,math
from collections import defaultdict
from itertools import combinations
import numpy as np
import pcbnew as k
from shapely.geometry import LineString,Point,box
from shapely.ops import nearest_points
import sys
rail=sys.argv[1] if len(sys.argv)>1 else "DOVDD"
source,nb={"AL1":("U1.18",6),"AL2":("U1.19",6),"DOVDD":("U151.6",21),"AVDD":("U152.6",6),"DVDD":("U153.5",5)}[rail]
b=k.LoadBoard('KiCad/Cyclope.kicad_pcb')
def xy(v):return (v.x/1e6,v.y/1e6)
F,I,B=k.F_Cu,k.In2_Cu,k.B_Cu
objects=defaultdict(list)
cuts=defaultdict(set)
edges=[]
parent={}
def root(i):
 parent.setdefault(i,i)
 if parent[i]!=i:parent[i]=root(parent[i])
 return parent[i]
def merge(a,c):parent[root(a)]=root(c)
pads=[]
for f in b.GetFootprints():
 for pad in f.Pads():
  if pad.GetNetname()!=rail:continue
  name=f.GetReference()+'.'+pad.GetNumber()
  pads.append(name)
  p=pad.GetBoundingBox()
  objects[f.GetLayer()].append((name,box(p.GetLeft()/1e6,p.GetTop()/1e6,p.GetRight()/1e6,p.GetBottom()/1e6),0))
for i,t in enumerate(b.GetTracks()):
 if t.GetNetname()!=rail:continue
 if isinstance(t,k.PCB_VIA):
  for z in [F,I,B]:objects[z].append(((i,z),Point(xy(t.GetPosition())),t.GetWidth(z)/2e6))
  for z,w,d in [(F,I,.67),(I,B,.33)]:
   edges.append(((i,z),(i,w),d/(math.pi*.2*.020)))
 else:
  line=LineString([xy(t.GetStart()),xy(t.GetEnd())])
  objects[t.GetLayer()].append((i,line,t.GetWidth()/2e6))
  cuts[i].update([0,line.length])
def node(obj,p):
 i,g,r=obj
 if type(i)!=int:return i
 x=round(g.project(p),8)
 if abs(g.length-x)<1e-7:x=g.length
 cuts[i].add(x)
 return (i,x)
for z,items in objects.items():
 for a,c in combinations(items,2):
  if a[1].distance(c[1])<=a[2]+c[2]+1e-8:
   p,q=nearest_points(a[1],c[1]);merge(node(a,p),node(c,q))
 for i,g,r in items:
  if type(i)!=int:continue
  pts=sorted(cuts[i])
  for x,y in zip(pts,pts[1:]):
   edges.append(((i,x),(i,y),(y-x)/(2*r*(.018 if z==I else .035))))
src=root(source)
ids={src:0}
for a,c,_ in edges:
 for t in (a,c):ids.setdefault(root(t),len(ids))
assert len(pads)==nb and all(root(p) in ids for p in pads)
G=np.zeros((len(ids),len(ids)))
for a,c,r in edges:
 i,j=ids[root(a)],ids[root(c)]
 if i==j:continue
 G[i,i]+=1/r;G[j,j]+=1/r;G[i,j]-=1/r;G[j,i]-=1/r
Z=np.linalg.inv(G[1:,1:])
assert np.allclose(Z@G[1:,1:],np.eye(len(Z)),atol=1e-6)
with open(rail+'.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow(['Depuis '+source,'R20_mOhm','R70_mOhm','Chute_70C_100mA_mV'])
 for p in sorted(pads):
  idx=ids[root(p)]
  R=0 if idx==0 else Z[idx-1,idx-1]*1.724e-2
  hot=R*(1+.00393*50)
  w.writerow([p,round(R,3),round(hot,3),round(.1*hot,3)])
if rail in ('AL1','AL2'):
 switch,sensor,report=('U151','R35','Mesure.csv') if rail=='AL1' else ('U152','R36','MesureAL2.csv')
 load=ids[root(switch+'.1')]-1
 sense=ids[root(sensor+'.1')]-1
 assert min(load,sense)>=0
 with open(report,'w') as stream:
  w=csv.writer(stream,delimiter=';',lineterminator='\n')
  w.writerow(['Cuivre_C',f'Charge_{switch}_mA',f'Perte_{sensor}_mV',f'Perte_{switch}_mV','Surestimation_rail_mV','Ecart_ADC_mV'])
  for temp in (20,70):
   for ma in (0,25,50,100,150,200):
    impedance=Z*1.724e-5*(1+.00393*(temp-20))
    # Pont 10k + 10k, ADC idéal, source 2800 mV
    divider=(2800-impedance[sense,load]*ma)/(20000+impedance[sense,sense])
    loss=impedance[:,load]*ma+impedance[:,sense]*divider
    delta=loss[load]-loss[sense]
    w.writerow([temp,ma,*[round(x,5) for x in (loss[sense],loss[load],delta,delta/2)]])
