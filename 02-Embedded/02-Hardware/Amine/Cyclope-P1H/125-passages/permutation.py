"""Permuter les emplacements compatibles en minimisant les grands écarts."""
from pathlib import Path
from scipy.optimize import linear_sum_assignment
exec(Path('precis.py').read_text().split('options=[]')[0])
def ink(f,angle):
 t=f.Reference();p=f.GetPosition();a=x(p.x);c=y(p.y)
 t.SetTextAngle(k.EDA_ANGLE(angle,k.DEGREES_T));t.SetPosition(p)
 poly=k.SHAPE_POLY_SET();t.TransformTextToPolySet(poly,0,4000,k.ERROR_OUTSIDE);q=poly.BBox()
 dx=math.ceil(max(a-x(q.GetLeft()),x(q.GetRight())-a))+1;dy=math.ceil(max(c-y(q.GetTop()),y(q.GetBottom())-c))+1
 pic=Image.new('L',(2*dx+1,2*dy+1));draw(pic,poly,a-dx,c-dy)
 return np.asarray(pic),dx,dy
def location(f):
 t=f.Reference();p=t.GetPosition()
 return round(x(p.x)),round(y(p.y)),round(t.GetDrawRotation().AsDegrees())
for h in (0,1):
 ff=[f for f in fps if int(f.GetLayer()!=0)==h]
 places=list(map(location,ff));n=len(ff)
 shapes=[{a:ink(f,a) for a in (0,90)} for f in ff]
 cost=np.full((n,n),1.e14)
 for i,f in enumerate(ff):
  p=f.GetPosition();a=x(p.x);c=y(p.y)
  for j,(u,v,o) in enumerate(places):
   pic,dx,dy=shapes[i][o];_,wx,wy=shapes[j][o]
   if i!=j and (dx>wx or dy>wy or (A[h,v-dy:v+dy+1,u-dx:u+dx+1]*pic).any()):continue
   d=math.hypot(u-a,v-c)/20
   cost[i,j]=d**4+2*d*d+(i!=j)*.1
 for i,j in zip(*linear_sum_assignment(cost)):
  u,v,o=places[j];t=ff[i].Reference();t.SetTextAngle(k.EDA_ANGLE(o,k.DEGREES_T));t.SetPosition(k.VECTOR2I_MM(76.5+u/20,63+v/20))
k.SaveBoard(file,b)
