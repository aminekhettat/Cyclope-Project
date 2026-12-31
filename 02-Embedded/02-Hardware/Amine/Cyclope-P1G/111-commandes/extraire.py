"""Former les îlots par contact du cuivre des pistes, pastilles et vias."""
import pcbnew as k,shapely as sh,csv
from collections import defaultdict
b=k.LoadBoard('../110-distribution/KiCad/Quatre/Principal.kicad_pcb')
nets={n:int(x) for n,x,y in list(csv.reader(open('../110-distribution/reprise.csv'),delimiter=';'))[1:]}
groupes=defaultdict(list)
def xy(p):
 x,y=k.ToMM(p)
 return (round((x-79)*20,5),round((y-63)*20,5))
def note(t,n,couches,g,points):
 if n in nets:groupes[n].append((couches,g,points))
for t in list(b.GetPads())+list(b.GetTracks()):
 n=t.GetNetname().split('/')[-1] or '-'
 z=[i for i,l in enumerate((k.F_Cu,k.B_Cu,k.In2_Cu)) if t.IsOnLayer(l)]
 if isinstance(t,k.PAD):
  r=t.GetBoundingBox()
  a=xy(r.GetPosition());c=xy(r.GetEnd())
  print('O',n,sum(1<<l for l in z),*a,*c,int(t.IsOnLayer(k.In2_Cu)))
  note(t,n,z,sh.box(*a,*c),[xy(t.GetPosition())])
 elif isinstance(t,k.PCB_VIA):
  a=xy(t.GetPosition());r=t.GetWidth(k.F_Cu)/100000
  print('T',n,7,*a,*a,max(r+2,t.GetDrillValue()/100000+4))
  note(t,n,z,sh.Point(a).buffer(r),[a])
 else:
  a,c=xy(t.GetStart()),xy(t.GetEnd());r=t.GetWidth()/100000
  print('T',n,sum(1<<l for l in z),*a,*c,r+2)
  m=max(1,round(max(abs(x-y) for x,y in zip(a,c))))
  note(t,n,z,sh.LineString([a,c]).buffer(r),[tuple(x+(y-x)*j/m for x,y in zip(a,c)) for j in range(m+1)])
for n,items in groupes.items():
 parts=[]
 for i,(z,g,pts) in enumerate(items):
  hits={j for j,(l,f,_) in enumerate(items[:i]) if set(z)&set(l) and g.distance(f)<.001}
  found=[p for p in parts if p&hits]
  parts=[p for p in parts if not p&hits]+[{i}.union(*found)]
 assert len(parts)==nets[n]+1,(n,len(parts),nets[n])
 for j,p in enumerate(parts):
  for x,y,l in sorted({(round(x),round(y),l) for i in p for l in items[i][0] if l<3 for x,y in items[i][2]}):print('P',n,j,x,y,l)
import numpy as np
for z in b.Zones():
 if z.GetNetname().endswith('/BAT'):
  r=z.Outline().Outline(0)
  g=sh.Polygon([xy(r.CPoint(n)) for n in range(r.PointCount())]).buffer(5.5)
  y,x=np.mgrid[0:420,0:850]
  for j,i in np.argwhere(sh.contains_xy(g,x,y)):print('X BAT',i,j)
