"""Tester une nouvelle position commune aux deux couches terminales."""
from chercher import *
b=load();idx=index(b)
box=Polygon([(76.5,63),(128,63),(128,82.55),(107,82.55),(107,83.45),(76.5,83.45)])
def accessible(scope,l,p,n,radius):
 tree,names=idx[l]
 ids=[i for i in tree.query(scope.buffer(.6)) if names[i]!=n]
 obstacles=sh.union_all(sh.buffer(tree.geometries[ids],.153+radius,quad_segs=12))
 return next((g for g in sh.get_parts(scope.difference(obstacles)) if g.covers(Point(p))),None)
with open('Mobile.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Net Origine Transit Fin x1 y1 x2 y2 Largeur Longueur Aire_mm2 x y Surplus_mm'.split())
 for n,l,t,last,a,c,path,*_ in couples(b):
  if last==l or a>c:continue
  width=max(t.GetWidth() for t in path)/1e6
  scope=LineString([a,c]).buffer(2).intersection(box.buffer(-.5-width/2))
  p=accessible(scope,l,a,n,width/2);q=accessible(scope,last,c,n,width/2)
  candidates=[]
  if p and q:
   free=p.intersection(q).intersection(box.buffer(-.702))
   for layer in (k.F_Cu,k.B_Cu,k.In2_Cu):
    if free.is_empty:break
    tree,names=idx[layer]
    ids=[i for i in tree.query(free.envelope.buffer(.6)) if names[i]!=n]
    free=free.difference(sh.union_all(sh.buffer(tree.geometries[ids],.355,quad_segs=16)))
   for geom in sh.get_parts(free):
    if geom.area<.0005:continue
    pt=sh.point_on_surface(geom)
    candidates.append((pt.distance(Point(a))+pt.distance(Point(c)),pt.x,pt.y,geom.area))
  length=sum(t.GetLength() for t in path)/1e6
  d,x,y,s=min(candidates) if candidates else (0,0,0,0)
  row=[n,*map(b.GetLayerName,(l,t,last)),*a,*c,width,round(length,5),round(s,6),round(x,4),round(y,4),round(d-length,4) if candidates else '']
  w.writerow(row)
  if candidates:print(row)
