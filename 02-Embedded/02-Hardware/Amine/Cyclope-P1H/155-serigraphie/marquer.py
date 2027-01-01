"""Recherche sur les contours KiCad, pas de 50 µm, deux orientations de lecture."""
import pcbnew as k,numpy as np,math,csv,sys
from scipy.signal import fftconvolve
from PIL import Image,ImageDraw
file='KiCad/Cyclope.kicad_pcb'
b=k.LoadBoard("../154-chgled/"+file)
width=float(sys.argv[1]) if len(sys.argv)>1 else .60
rng=np.random.default_rng(128)
shape=(2,410,1031)
C=np.zeros(shape,dtype=np.int32);P=np.zeros_like(C)
def x(v):return (v/1e6-76.5)*20
def y(v):return (v/1e6-63)*20
def draw(img,ps,dx=0,dy=0):
 d=ImageDraw.Draw(img)
 for i in range(ps.OutlineCount()):
  chain=ps.COutline(i)
  pts=[chain.CPoint(j) for j in range(chain.PointCount())]
  if len(pts)>2:d.polygon([(round(x(t.x)-dx),round(y(t.y)-dy)) for t in pts],fill=1)
masks=[Image.new('L',(1031,410)) for _ in range(2)]
fps=sorted(b.GetFootprints(),key=lambda f:f.GetReference())
for f in fps:
 h=int(f.GetLayer()!=0);fab=[]
 for p in f.Pads():
  if not p.IsOnLayer(k.F_Mask) and not p.IsOnLayer(k.B_Mask) and not p.GetDrillSize().x:continue
  a=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(a,p.GetLayer(),55000,4000,k.ERROR_OUTSIDE)
  draw(masks[h],a)
  if p.GetDrillSize().x:draw(masks[1-h],a)
 for o in f.GraphicalItems():
  if o.GetLayer() in (k.F_SilkS,k.B_SilkS):
   a=k.SHAPE_POLY_SET();o.TransformShapeToPolygon(a,o.GetLayer(),25000,4000,k.ERROR_OUTSIDE);draw(masks[h],a)
  if o.GetLayer() in (k.F_Fab,k.B_Fab) and o.GetClass()=='PCB_SHAPE':fab.append(o.GetBoundingBox())
 if fab and not f.GetReference().startswith("TP"):
  q=fab[0]
  for a in fab[1:]:q.Merge(a)
  C[h,max(0,int(y(q.GetTop()))):max(0,int(y(q.GetBottom()))+1),max(0,int(x(q.GetLeft()))):max(0,int(x(q.GetRight()))+1)]=1
A=np.stack([np.asarray(m) for m in masks]).astype(np.float32)
A[:,:6,:]=A[:,:,:6]=A[:,:,-6:]=A[:,403:,:]=A[:,385:,604:]=100
def sums(a,w,u):
 m=np.pad(a,((1,0),(1,0))).cumsum(0,dtype=np.int32).cumsum(1,dtype=np.int32)
 return m[u:,w:]+m[:-u,:-w]-m[u:,:-w]-m[:-u,w:]
for name,j,w in [('CYCLOPE GEN3 H155',103,.56),('BLIND SYSTEMS',299,.65)]:
 t=k.PCB_TEXT(b);t.SetLayer(k.B_SilkS);t.SetMirrored(True);t.SetText(name)
 t.SetTextSize(k.VECTOR2I_MM(w,.8));t.SetTextThickness(120000)
 t.SetTextAngle(k.EDA_ANGLE(90,k.DEGREES_T));t.SetPosition(k.VECTOR2I_MM(126.95,63+j/20));b.Add(t)
 poly=k.SHAPE_POLY_SET();t.TransformTextToPolySet(poly,0,4000,k.ERROR_OUTSIDE)
 q=poly.BBox();print(name,x(q.GetLeft()),y(q.GetTop()),x(q.GetRight()),y(q.GetBottom()))
 assert not np.any((A[1]+C[1])[int(y(q.GetTop())):int(y(q.GetBottom()))+1,int(x(q.GetLeft())):int(x(q.GetRight()))+1])
A[1,:,995:]=100
H=np.zeros_like(C)
for o in b.GetTracks():
 if isinstance(o,k.PCB_VIA):
  p=o.GetPosition();i,j=round(x(p.x)),round(y(p.y));H[:,j-2:j+3,i-2:i+3]=1
from scipy.optimize import linear_sum_assignment
def shape(t):
 poly=k.SHAPE_POLY_SET();t.TransformTextToPolySet(poly,0,4000,k.ERROR_OUTSIDE)
 return poly.BBox()
def centre(f):
 p=f.GetPosition();return x(p.x),y(p.y)
def rect(t):
 q=shape(t);return (slice(max(0,math.floor(y(q.GetTop()))),math.ceil(y(q.GetBottom()))+1),slice(max(0,math.floor(x(q.GetLeft()))),math.ceil(x(q.GetRight()))+1))
def apply(t,p,angle):
 t.SetTextAngle(k.EDA_ANGLE(angle,k.DEGREES_T));t.SetPosition(p)
def pos(t):return t.GetPosition(),t.GetTextAngle().AsDegrees()
def score(d):
 return d+np.maximum(0,d-6400)*.35+np.maximum(0,d-25600)*.8+(d>6400)*3700
def exchange(h):
 fs=[f for f in fps if int(f.GetLayer()!=0)==h]
 slots=[pos(f.Reference()) for f in fs];cost=np.full((len(fs),len(fs)),1e9)
 boxes=[rect(f.Reference()) for f in fs]
 for i,f in enumerate(fs):
  t=f.Reference();a,c=centre(f)
  for j,(p,angle) in enumerate(slots):
   d=(x(p.x)-a)**2+(y(p.y)-c)**2
   if i!=j and d>300**2:continue
   apply(t,p,angle);r=rect(t);s=boxes[j]
   if i!=j and (any(l.start<m.start-1 or l.stop>m.stop+1 for l,m in zip(r,s)) or A[h][r].any()):continue
   cost[i,j]=score(d)+150000*C[h][r].any()+50*H[h][r].sum()
  apply(t,*slots[i])
 for i,j in zip(*linear_sum_assignment(cost)):
  apply(fs[i].Reference(),*slots[j])
def improve(h):
 fs=[f for f in fps if int(f.GetLayer()!=0)==h]
 occupied=np.zeros_like(C[h])
 for f in fs:occupied[rect(f.Reference())]+=1
 def prior(f):
  a,c=centre(f);t=f.Reference();p=t.GetPosition()
  return score((x(p.x)-a)**2+(y(p.y)-c)**2)+150000*C[h][rect(t)].any()
 for f in sorted(fs,key=prior,reverse=True):
  if prior(f)<2800:continue
  t=f.Reference();a,c=centre(f);best=prior(f)+50*H[h][rect(t)].sum()
  sol=pos(t);occupied[rect(t)]-=1
  for angle in [0,90]:
   p=k.VECTOR2I_MM(76.5,63);apply(t,p,angle);q=shape(t)
   dx=math.ceil(max(-x(q.GetLeft()),x(q.GetRight())));dy=math.ceil(max(-y(q.GetTop()),y(q.GetBottom())))
   w,u=2*dx+1,2*dy+1
   # Les emplacements nouveaux réservent le rectangle imprimé et une garde entre textes.
   j,i=np.where(sums(A[h]+occupied,w+2,u+2)==0)
   if not len(i):continue
   d=(i+dx+1-a)**2+(j+dy+1-c)**2
   costs=score(d)+150000*(sums(C[h],w,u)[j+1,i+1]>0)+50*sums(H[h],w,u)[j+1,i+1]
   m=np.argmin(costs)
   if costs[m]<best:
    best=costs[m];sol=(k.VECTOR2I_MM(76.5+float(i[m]+dx+1)/20,63+float(j[m]+dy+1)/20),angle)
  apply(t,*sol);occupied[rect(t)]+=1
for h in range(2):
 for _ in range(2):exchange(h);improve(h)
k.SaveBoard(file,b)
