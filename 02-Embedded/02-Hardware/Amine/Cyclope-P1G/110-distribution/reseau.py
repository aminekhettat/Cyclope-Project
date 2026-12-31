import pcbnew as k,shapely as sh,numpy as np
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
def contour(z):
 r=z.Outline().Outline(0)
 return sh.Polygon([k.ToMM(r.CPoint(n)) for n in range(r.PointCount())])
def tracer(b,w):
 h=.05
 y,x=np.mgrid[0:411,0:391]
 X,Y=79+h*x,63+h*y
 def idx(pt):
  i,j=np.rint((np.array(pt)-[79,63])/h).astype(int)
  return j*x.shape[1]+i
 def point(i):return k.VECTOR2I_MM(float(round(X.flat[i],4)),float(round(Y.flat[i],4)))
 pts=[];obs=[]
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA):
   a=k.ToMM(t.GetPosition())
   if t.GetNetname()=='VIO':pts.append(idx(a))
   else:obs.append(sh.Point(a).buffer(max(k.ToMM(t.GetWidth(k.In2_Cu))/2+.1,k.ToMM(t.GetDrillValue())/2+.2)))
  elif t.GetLayer()==k.In2_Cu:obs.append(sh.LineString([k.ToMM(t.GetStart()),k.ToMM(t.GetEnd())]).buffer(k.ToMM(t.GetWidth())/2+.1))
 for z in b.Zones():
  if z.GetNetname()=='V33':bord=contour(z).buffer(-.5)
  if z.GetNetname().endswith('/BAT'):obs.append(contour(z).buffer(.19))
 for z in b.FindFootprintByReference('U4').Zones():obs.append(contour(z))
 for pad in b.GetPads():
  if pad.IsOnLayer(k.In2_Cu):
   box=pad.GetBoundingBox()
   obs.append(sh.box(*k.ToMM(box.GetPosition()),*k.ToMM(box.GetEnd())).buffer(.2))
 libre=bord.difference(sh.union_all(obs)).buffer(-w/2-.004)
 ok=sh.contains_xy(libre,X,Y)
 assert ok.ravel()[pts].all()
 i=np.arange(x.size).reshape(x.shape)
 links=[]
 for dy,dx in [(0,1),(1,0),(1,1),(1,-1)]:
  j=np.roll(i,(dy,dx),(0,1))
  m=ok&ok.ravel()[j]
  links.append((i[m],j[m],np.ones(m.sum())*np.hypot(dx,dy)))
 a,c,v=map(np.concatenate,zip(*links))
 graph=sparse.csr_matrix((v,(a,c)),shape=(x.size,x.size))
 tree=[min(pts)];todo=set(pts)-set(tree)
 while todo:
  dist,prev,_=dijkstra(graph,directed=False,indices=tree,min_only=True,return_predecessors=True)
  n=min(todo,key=lambda q:(dist[q],q))
  assert np.isfinite(dist[n]),[k.ToMM(point(q)) for q in todo]
  todo.remove(n)
  path=[n]
  while dist[path[-1]]>0:
   u=path[-1]
   stride=x.shape[1]
   steps=[s for s in (1,-1,stride,-stride,stride+1,stride-1,1-stride,-1-stride) if abs(dist[u+s]+(1 if abs(s) in (1,stride) else np.sqrt(2))-dist[u])<1e-7]
   path.append(u+next((s for s in steps if len(path)>1 and s==u-path[-2]),steps[0]))
  tree.extend(path)
  ix=np.r_[0,np.flatnonzero(np.diff(path,2))+1,len(path)-1]
  for u,v in zip(ix,ix[1:]):
   t=k.PCB_TRACK(b);t.SetLayer(k.In2_Cu);t.SetNet(b.FindNet('VIO'))
   t.SetStart(point(path[u]));t.SetEnd(point(path[v]));t.SetWidth(k.FromMM(w));b.Add(t)
