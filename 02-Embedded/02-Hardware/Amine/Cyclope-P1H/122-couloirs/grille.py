import pcbnew as k
from collections import defaultdict
b=k.LoadBoard('KiCad/Cyclope.kicad_pcb')
nets=defaultdict(set)
def x(v):return (v/1e6-76.5)*20
def y(v):return (v/1e6-63)*20
for f in b.GetFootprints():
 for p in f.Pads():
  if not p.GetDrillSize().x and not (p.IsOnLayer(k.F_Cu) or p.IsOnLayer(k.B_Cu)):continue
  n=p.GetNetname() or 'hole';q=p.GetBoundingBox();h=int(f.GetLayer()!=0);dr=int(bool(p.GetDrillSize().x))
  e=2.2 if n=="hole" else 0;print('O',n,2 if dr else h,x(q.GetLeft())-e,y(q.GetTop())-e,x(q.GetRight())+e,y(q.GetBottom())+e,dr)
  if n.startswith('unconnected-') or n=='hole':continue
  pp=p.GetPosition();a=(round(x(pp.x)),round(y(pp.y)),h)
  assert 0<a[0]<1030 and 0<a[1]<409,(n,a)
  if n in ('GND','V33'):print('H' if dr else 'P',n,*a)
  else:nets[n].add(a)
for n,pts in nets.items():
 dest=[min(pts)];pts.remove(dest[0])
 while pts:
  _,p,q=min(((p[0]-q[0])**2+(p[1]-q[1])**2+2500*(p[2]!=q[2]),p,q) for p in pts for q in dest)
  print('L',n,*p,*q);dest.append(p);pts.remove(p)
