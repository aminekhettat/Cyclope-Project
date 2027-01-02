"""Recherche locale des rectangles libres sur les deux faces avec les textes KiCad réels."""
from base import *
import numpy as np,math
from PIL import Image,ImageDraw
import formes
b=k.LoadBoard(str(dest/'Cyclope.kicad_pcb'))
source=Path('../155-serigraphie/marquer.py').read_text()
exec(source[source.index('rng='):source.index('for name,j,w')].replace('55000,4000','165000,1500').replace('25000,4000','50000,1500'))
exec(source[source.index('def shape('):source.index('def exchange(')])
rows=[]
for h,l in enumerate([k.F_SilkS,k.B_SilkS]):
 mask=A[h].astype(np.int32)
 items=[]
 for t in b.GetDrawings():
  if t.GetLayer()!=l or t.GetClass()!='PCB_TEXT':continue
  if t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H288')
  items.append((t.GetText(),t,pos(t)[0],True))
 for f in fps:
  t=f.Reference()
  if t.GetLayer()==l and t.IsVisible():items.append((f.GetReference(),t,f.GetPosition(),False))
 def order(item):
  n,t,p,fixed=item
  i,j=round(x(p.x)),round(y(p.y))
  density=mask[max(j-60,0):j+60,max(i-60,0):i+60].mean()
  return -int(fixed),-len(n),-density,n
 cache={}
 for name,t,p,fixed in sorted(items,key=order):
  if len(rows)%20==0:print(h,name,len(rows),flush=True)
  t.SetTextSize(k.VECTOR2I_MM(.60,1));t.SetTextThickness(150000)
  best=1e20;solution=None
  for angle in ([90] if fixed else [0,90]):
   apply(t,pt(76.5,63),angle);q=shape(t)
   dx=math.ceil(max(-x(q.GetLeft()),x(q.GetRight())));dy=math.ceil(max(-y(q.GetTop()),y(q.GetBottom())))
   w,u=2*dx+1,2*dy+1
   if (w,u) not in cache:
    j,i=np.where(sums(A[h],w+2,u+2)==0)
    cache[w,u]=i+1,j+1,sums(C[h],w,u)
   i,j,cost=cache[w,u]
   dxs=i+dx-x(p.x);dys=j+dy-y(p.y)
   d=dxs**2+dys**2
   space=sums(mask,w+2,u+2)[j-1,i-1]==0
   if not space.any():continue
   check=[np.argmin(d+130000*(cost[j,i]>0)+1e12*(~space))]
   def available(z):
    return not mask[j[z]-1:j[z]+u+1,i[z]-1:i[z]+w+1].any()
   for idx in check:
    val=d[idx]+130000*(cost[j[idx],i[idx]]>0)
    if val>=best:break
    if available(idx):
     best=val;solution=(int(i[idx]),int(j[idx]),dx,dy,w,u,angle,d[idx],cost[j[idx],i[idx]])
     break
  if not solution:raise RuntimeError(('Plus de place',name,len(rows)))
  i,j,dx,dy,w,u,angle,d,c=solution
  mask[j-1:j+u+1,i-1:i+w+1]=1
  new=pt(76.5+(i+dx)/20,63+(j+dy)/20)
  apply(t,new,angle)
  rows.append([name,h,*xy(new),angle,round(math.sqrt(d)/20,4),int(c)])
 assert len(items)>0
assert len(rows)==168
with open('Positions.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Nom Face X_mm Y_mm Angle Distance_mm Corps_pixels'.split());w.writerows(rows)
print(len(rows),max(r[-2] for r in rows),sum(r[-1]>0 for r in rows))
save(b)
