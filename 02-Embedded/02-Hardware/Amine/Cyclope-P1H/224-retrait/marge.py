import sys
sys.path.insert(0,'../223-led')
from carte import *
src=Path('../223-led/Voyant')
def lecture(b):
 axes=[]
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA) or t.GetNetname() not in ('VRTC','CHGLED'):continue
  if t.GetLayer() not in (k.In2_Cu,k.B_Cu):continue
  a,z=xy(t.GetStart()),xy(t.GetEnd())
  if min(a[1],z[1])<63.57:axes.append((t.GetNetname(),a,z,t))
 return axes
def obstacles(b,l,n):
 for t in b.GetTracks():
  if t.GetNetname()==n or not t.IsOnLayer(l):continue
  if isinstance(t,k.PCB_VIA):
   yield t.GetNetname(),Point(xy(t.GetPosition())),t.GetWidth(l)/2e6,'via'
  else:yield t.GetNetname(),LineString([xy(t.GetStart()),xy(t.GetEnd())]),t.GetWidth()/2e6,'piste'
 for f in b.GetFootprints():
  for p in f.Pads():
   if not p.IsOnLayer(l) or p.GetNetname()==n:continue
   q=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(q,l,0,100,k.ERROR_INSIDE)
   yield p.GetNetname(),sh.union_all(list(poly(q))),0,f.GetReference()+'.'+p.GetNumber()
def diag():
 b=load(src);rows=[]
 for n,l in [('VRTC',k.In2_Cu),('CHGLED',k.B_Cu)]:
  obs=list(obstacles(b,l,n))
  for net,a,z,t in lecture(b):
   if net!=n or a[1]!=z[1]:continue
   assert l==t.GetLayer() and a[0]<z[0]
   for y in [a[1],63.57]:
    test=LineString([(a[0],y),(z[0],y)])
    dist,q,knd=min((test.distance(g)-r-t.GetWidth()/2e6,q,knd) for q,g,r,knd in obs)
    rows.append([n,*a,*z,y,dist,q,knd])
 with open('Obstacles.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net X Y U V TestY Jeu_mm Voisin Type'.split());w.writerows(sorted(rows))
if __name__=='__main__':diag()
