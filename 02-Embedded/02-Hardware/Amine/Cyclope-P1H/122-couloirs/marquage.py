"""Optimisation locale. Les repères non résolus restent visibles et signalés au DRC."""
import pcbnew as k,numpy as np
file='KiCad/Cyclope.kicad_pcb'
b=k.LoadBoard(file)
A=np.zeros((2,206,517),dtype=np.int32)
A[:,:2,:]=A[:,:,:2]=A[:,:,-4:]=A[:,203:,:]=A[:,194:,303:]=500
def x(p):return round((p/1e6-76.5)*10)
def y(p):return round((p/1e6-63)*10)
def add(h,o,val):
 q=o.GetBoundingBox()
 A[h,max(0,y(q.GetTop())):max(0,y(q.GetBottom())+1),max(0,x(q.GetLeft())):max(0,x(q.GetRight())+1)]+=val
for f in b.GetFootprints():
 h=int(f.GetLayer()!=0)
 for p in f.Pads():
  add(h,p,10)
  if p.GetDrillSize().x:add(1-h,p,10)
 for o in f.GraphicalItems():
  if o.GetLayer() in (k.F_SilkS,k.B_SilkS):add(h,o,3)
for f in sorted(b.GetFootprints(),key=lambda f:(-len(f.GetReference()),f.GetReference())):
 h=int(f.GetLayer()!=0);t=f.Reference();p=f.GetPosition();a=x(p.x);c=y(p.y)
 t.SetKeepUpright(False)
 best=float('inf')
 for angle in [0,90]:
  t.SetTextAngle(k.EDA_ANGLE(angle-f.GetOrientationDegrees(),k.DEGREES_T));t.SetPosition(p)
  q=t.GetBoundingBox();w=round(q.GetWidth()/1e5)+1;u=round(q.GetHeight()/1e5)+1
  i=max(0,a-48-w//2);j=max(0,c-48-u//2)
  m=A[h,j:c+49+u//2,i:a+49+w//2].cumsum(0).cumsum(1)
  s=m[u:,w:]+m[:-u,:-w]-m[u:,:-w]-m[:-u,w:]
  X=np.arange(s.shape[1])+i+w/2+1;Y=np.arange(s.shape[0])+j+u/2+1
  cost=s*7+(X-a)**2+(Y[:,None]-c)**2
  v,l=np.unravel_index(cost.argmin(),s.shape)
  if cost[v,l]<best:
   best=cost[v,l];choice=(angle,k.VECTOR2I_MM(76.5+float(X[l])/10,63+float(Y[v])/10))
 t.SetTextAngle(k.EDA_ANGLE(choice[0]-f.GetOrientationDegrees(),k.DEGREES_T));t.SetPosition(choice[1]);add(h,t,8)
k.SaveBoard(file,b)
