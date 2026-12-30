from lecture import *
import math,csv,heapq
from pathlib import Path
out=[]
for idx,pcb in enumerate([b,k.LoadBoard('KiCad/P1A.kicad_pcb')]):
 plan=next(z for z in pcb.Zones() if z.GetNetname()=='GND').GetFilledPolysList(k.In1_Cu)
 for net in nets:
  graph={};vias=0;gap=0;length=0
  def edge(p,q,w):
   graph.setdefault(p,[]).append((q,w));graph.setdefault(q,[]).append((p,w))
  for t in pcb.GetTracks():
   if t.GetNetname()!=net:continue
   if isinstance(t,k.PCB_VIA):vias+=1;continue
   a,c=xy(t.GetStart()),xy(t.GetEnd())
   l=math.dist(a,c);length+=l
   if net=="USB_DM" and a==(115.8,75.5) and c==(115.8,73.0):
    q=(115.8,73.8);edge(a,q,math.dist(a,q));edge(q,c,math.dist(q,c))
   else:edge(a,c,l)
   n=math.ceil(l/.02)
   for i in range(n):
    v=k.VECTOR2I(*[round(1e6*(x+(y-x)*(i+.5)/n)) for x,y in zip(a,c)])
    if not plan.Contains(v):gap+=l/n
  def path(ref,pad,target):
   def pin(r,j):
    p=next(p for f in pcb.GetFootprints() if f.GetReference()==r for p in f.Pads() if p.GetNetname()==net and (not j or p.GetNumber()==j))
    a=xy(p.GetPosition());q=min(graph,key=lambda x:math.dist(a,x));assert math.dist(q,a)<.11
    return q
   src=pin(ref,pad);dst=pin(target,None)
   queue=[(0,src)];done=set()
   while queue:
    d,a=heapq.heappop(queue)
    if a==dst:return round(d,4)
    if a in done:continue
    done.add(a)
    for c,w in graph[a]:heapq.heappush(queue,(d+w,c))
   raise ValueError(net)
  r,tv,pin=('R19','D1','6') if net.endswith('P') else ('R20','D2','7')
  m=dict(version=idx,net=net,total_mm=round(length,4),vias=vias,hors_plan_mm=round(gap,3))
  for orient in 'AB':
   m[orient]=path('J1',orient+pin,r) if net.startswith('USB') else path(r,None,'U4')
   m['TVS_'+orient]=path('J1',orient+pin,tv) if net.startswith('USB') else ''
  print(m);out.append(m)
with open('mesures.csv','w') as f:
 w=csv.DictWriter(f,out[0],delimiter=';');w.writeheader();w.writerows(out)
