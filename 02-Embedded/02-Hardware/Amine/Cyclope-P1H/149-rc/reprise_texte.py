"""Rechercher les positions locales libres sur les glyphes après la passe rectangulaire."""
import re
from pathlib import Path
src=Path('precis.py').read_text()
exec(src[:src.index('options=[]')])
exclusions={"R112","R113","C112","TP25","TP30","R5","R13","TP3"}
fps.sort(key=lambda f:f.GetReference()!='R35')
for idx,f in enumerate(fps):
 r=f.GetReference()
 if r not in exclusions:continue
 h=int(f.GetLayer()!=0);t=f.Reference();p=f.GetPosition();a=x(p.x);c=y(p.y)
 fields=Image.new('L',(1031,410));rects=np.zeros_like(A[h])
 for g in fps:
  if g.GetReference()==r or int(g.GetLayer()!=0)!=h:continue
  gt=g.Reference();poly=k.SHAPE_POLY_SET();gt.TransformTextToPolySet(poly,100000,4000,k.ERROR_OUTSIDE)
  draw(fields,poly)
  q=poly.BBox();rects[max(0,int(y(q.GetTop()))):int(y(q.GetBottom()))+1,max(0,int(x(q.GetLeft()))):int(x(q.GetRight()))+1]=1
 obstacle=np.maximum(A[h],np.asarray(fields))
 best=1e30
 for angle in [0,90]:
  t.SetTextAngle(k.EDA_ANGLE(angle,k.DEGREES_T));t.SetPosition(p)
  poly=k.SHAPE_POLY_SET();t.TransformTextToPolySet(poly,0,4000,k.ERROR_OUTSIDE);q=poly.BBox()
  dx=math.ceil(max(a-x(q.GetLeft()),x(q.GetRight())-a))+1;dy=math.ceil(max(c-y(q.GetTop()),y(q.GetBottom())-c))+1
  w=2*dx+1;u=2*dy+1
  ink=Image.new('L',(w,u));draw(ink,poly,a-dx,c-dy)
  static=np.rint(fftconvolve(obstacle,np.asarray(ink,dtype=np.float32)[::-1,::-1],mode='valid')).astype(np.int32)
  body=sums(C[h],w,u);adj=sums(rects,w,u)
  X=np.arange(static.shape[1])+dx;Y=np.arange(static.shape[0])+dy
  dist=(X-a)**2+(Y[:,None]-c)**2
  cost=static*2000000.+dist+body*300+adj*150+(adj>0)*6000
  j,i=np.unravel_index(cost.argmin(),cost.shape)
  if cost[j,i]<best:
   best=cost[j,i];solution=(angle,i+dx,j+dy,static[j,i],round(np.sqrt(dist[j,i])/20,3),adj[j,i])
 angle,i,j,conf,d,over=solution
 print(r,angle,i,j,conf,d,over)
 t.SetTextAngle(k.EDA_ANGLE(angle,k.DEGREES_T));t.SetPosition(k.VECTOR2I_MM(76.5+float(i)/20,63+float(j)/20))
k.SaveBoard(file,b)
