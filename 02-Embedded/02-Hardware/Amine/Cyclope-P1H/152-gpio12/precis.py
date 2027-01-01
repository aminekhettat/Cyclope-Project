"""Recherche sur les contours KiCad, pas de 50 µm, deux orientations de lecture."""
import pcbnew as k,numpy as np,math,csv,sys
from scipy.signal import fftconvolve
from PIL import Image,ImageDraw
file='KiCad/Cyclope.kicad_pcb'
b=k.LoadBoard(file)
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
 if fab:
  q=fab[0]
  for a in fab[1:]:q.Merge(a)
  C[h,max(0,int(y(q.GetTop()))):max(0,int(y(q.GetBottom()))+1),max(0,int(x(q.GetLeft()))):max(0,int(x(q.GetRight()))+1)]=1
A=np.stack([np.asarray(m) for m in masks]).astype(np.float32)
A[:,:6,:]=A[:,:,:6]=A[:,:,-6:]=A[:,403:,:]=A[:,385:,604:]=100
def sums(a,w,u):
 m=np.pad(a,((1,0),(1,0))).cumsum(0,dtype=np.int32).cumsum(1,dtype=np.int32)
 return m[u:,w:]+m[:-u,:-w]-m[u:,:-w]-m[:-u,w:]
options=[];chosen={}
for f in fps:
 h=int(f.GetLayer()!=0);t=f.Reference();p=f.GetPosition();a=x(p.x);c=y(p.y)
 t.SetKeepUpright(False);t.SetTextWidth(round(width*1e6));t.SetTextHeight(800000);t.SetTextThickness(120000)
 lim=190 if f.GetReference() in ["U4","J1","J2","J3"] else 138
 choices=[]
 for angle in [0,90]:
  t.SetTextAngle(k.EDA_ANGLE(angle,k.DEGREES_T));t.SetPosition(p)
  poly=k.SHAPE_POLY_SET();t.TransformTextToPolySet(poly,0,4000,k.ERROR_OUTSIDE)
  q=poly.BBox()
  dx=math.ceil(max(a-x(q.GetLeft()),x(q.GetRight())-a))+1;dy=math.ceil(max(c-y(q.GetTop()),y(q.GetBottom())-c))+1
  w=2*dx+1;u=2*dy+1
  ink=Image.new('L',(w,u));draw(ink,poly,a-dx,c-dy)
  i=max(0,int(a-lim-dx));j=max(0,int(c-lim-dy))
  left=(h,slice(j,int(c+lim+dy)+1),slice(i,int(a+lim+dx)+1))
  static=np.rint(fftconvolve(A[left],np.asarray(ink,dtype=np.float32)[::-1,::-1],mode='valid')).astype(np.int32)
  body=sums(C[left],w,u)
  X=np.arange(static.shape[1])+i+dx;Y=np.arange(static.shape[0])+j+dy
  dist=(X-a)**2+(Y[:,None]-c)**2
  cost=(static*1200+(static>0)*30000000+dist+body*25+np.maximum(0,dist-4800)*6+(body>0)*2800+angle*2).astype(np.int32)
  choices.append((left,w,u,angle,cost))
 options.append(choices)
def choose(idx,factor):
 opt=options[idx];best=1e30
 if idx in chosen:P[chosen[idx][0]]-=1
 for left,w,u,angle,static in opt:
  m=sums(P[left],w,u)
  cost=static+factor*m
  j,i=np.unravel_index(cost.argmin(),cost.shape)
  if cost[j,i]<best:
   best=cost[j,i];i+=left[2].start;j+=left[1].start
   solution=((left[0],slice(j,j+u),slice(i,i+w)),angle,i+w//2,j+u//2)
 chosen[idx]=solution;P[solution[0]]+=1
for factor in [70,180,500,1500,5000,20000,60000,150000,400000,800000]:
 order=sorted(rng.permutation(len(fps)),key=lambda i:fps[i].GetReference() not in ("C151","C155","C112","C154","C601","C301","U151","U153")) if factor==70 else rng.permutation(len(fps))
 for idx in order:choose(idx,factor)
with open('Reperes.csv','w') as stream:
 out=csv.writer(stream,delimiter=';',lineterminator='\n');out.writerow(['Repère','Dos','Angle','Distance_origine_mm','Boîte_proche_masque_ou_trait','Boîtes_voisines','Corps_Fab'])
 for idx,f in enumerate(fps):
  r,angle,i,j=chosen[idx];p=f.GetPosition();t=f.Reference()
  t.SetTextAngle(k.EDA_ANGLE(angle,k.DEGREES_T));t.SetPosition(k.VECTOR2I_MM(76.5+float(i)/20,63+float(j)/20))
  out.writerow([f.GetReference(),r[0],angle,round(math.hypot(i-x(p.x),j-y(p.y))/20,3),int(np.any(A[r])),int(np.any(P[r]>1)),int(np.any(C[r]))])
k.SaveBoard(file,b)
