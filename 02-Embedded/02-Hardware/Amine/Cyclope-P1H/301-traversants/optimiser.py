"""Ajustement des axes sous contraintes de séparation à empilage et largeurs constants."""
from base import *
sys.path.insert(0,'../156-distribution')
from cuivre4 import sh,Point,LineString,poly
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from collections import defaultdict,Counter
b=build()
nodes={};cost=[];bounds=[];eq=[];meta=[];ats={};xys={}
def var(lo,hi,penalty):
 cost.append(penalty);bounds.append((lo,hi));return len(cost)-1
def ge(coeff,right):
 if not coeff:assert right<=1e-8
 else:eq.append((coeff,right))
def node(key,p,locked=False):
 if key in nodes and locked:
  for i in nodes[key]:bounds[i]=(0,0)
 if key not in nodes:
  moves=[]
  lim=0 if locked else .10
  for axis in (0,1):
   m=var(-lim,lim,0);absval=var(0,lim,1)
   moves.append(m);ge({absval:1,m:-1},0);ge({absval:1,m:1},0)
  nodes[key]=moves
 return nodes[key]
def trackkey(n,l,p):return (n,l,p)
def insert(n,kind,l,g,w,points,item):
 meta.append((n,kind,l,g,w,points,item))
tracks=b.GetTracks()
for t in tracks:
 n=t.GetNetname();l=t.GetLayer();p=xy(t.GetStart());q=xy(t.GetEnd())
 locked=t.IsLocked() or (n.startswith('USB_') and not (n=='USB_DM' and l==2 and max(p[1],q[1])>=78.3)) or n in ('DP','DM')
 if isinstance(t,k.PCB_VIA):
  m=node(t.m_Uuid.AsString(),p,locked)
  assert t.GetDrill()==200000
  insert(n,'via' ,-1,Point(p),t.GetWidth(0)/2e6,[(p,m)],t)
  ats[t.m_Uuid.AsString()]=[m]
 else:
  a=node(trackkey(n,l,p),p,locked);d=node(trackkey(n,l,q),q,locked)
  ats[t.m_Uuid.AsString()]=[a,d]
  insert(n,'track',l,LineString([p,q]),t.GetWidth()/2e6,[(p,a),(q,d)],t)
  diff=np.subtract(q,p);length=np.linalg.norm(diff)
  if length<1.e-6:continue
  # Préserver la direction des axes et interdire le retournement des microsegments.
  dx,dy=diff/length
  for vx,vy,target in [(dy,-dx,0),(-dy,dx,0),(dx,dy,-.94*length)]:
   ge({a[0]:-vx,a[1]:-vy,d[0]:vx,d[1]:vy},target)
for f in b.GetFootprints():
 for pad in f.Pads():
  p=k.SHAPE_POLY_SET();pad.TransformShapeToPolygon(p,f.GetLayer(),0,500,k.ERROR_OUTSIDE)
  for g in poly(p):
   insert(pad.GetNetname(),'pad',-1 if pad.GetDrillSize().x else f.GetLayer(),g,0,[],pad)
for t in b.GetDrawings():
 if t.GetLayer()==k.Edge_Cuts:insert('@','edge',-1,LineString([xy(t.GetStart()),xy(t.GetEnd())]),0,[],t)
tree=sh.STRtree([r[3] for r in meta])
def pointco(p,m,x,y):
 return {m[0]:x,m[1]:y} if m else {}
def together(a,d):
 if a==d:return
 for i,j in zip(a,d):
  ge({i:1,j:-1},0);ge({i:-1,j:1},0)
def anchor(a):
 for j in a:bounds[j]=(0,0)
def merge(t,u):
 a=defaultdict(float)
 for i,c in t.items():a[i]+=c
 for i,c in u.items():a[i]+=c
 return dict(a)
risks=[]
for i,(n,kind,l,g,r,pts,t) in enumerate(meta):
 if not pts:continue
 for j in tree.query(g,predicate='dwithin',distance=1.35):
  if j<=i:continue
  nn,typ,ll,h,w,other,s=meta[j]
  if l!=-1 and ll!=-1 and l!=ll:continue
  D=g.distance(h)
  if n==nn:
   if D<=r+w+.0001:
    if typ=='pad':
     for p,m in pts:
      if h.distance(Point(p))<=r+.0001:
       if kind=='via' or not h.contains(Point(p)):anchor(m)
       else:
        radius=max(0,(h.boundary.distance(Point(p))-.025)/1.415)
        for z in m:bounds[z]=(max(bounds[z][0],-radius),min(bounds[z][1],radius))
    elif kind=='track' and typ=='track':
     if not {p for p,m in pts}&{p for p,m in other}:
      for p,m in pts:
       if Point(p).distance(h)<r+w+.0001:
        for q,a in other:together(a,m)
      for q,a in other:
       if Point(q).distance(g)<r+w+.0001:
        for p,m in pts:together(m,a)
    elif {kind,typ}=={'track','via'}:
     (v,m),seg=(pts[0],other) if kind=='via' else (other[0],pts)
     near=[a for p,a in seg if np.linalg.norm(np.subtract(p,v))<=r+w+.0001]
     if not near:
      for p,a in seg:together(m,a)
     else:
      for p,a in seg:
       if a not in near:continue
       dist=np.linalg.norm(np.subtract(p,v))
       room=max(0,min(.045,(r+w-dist-.12)/1.415))
       for z,k0 in zip(m,a):
        ge({z:1,k0:-1},-room);ge({z:-1,k0:1},-room)
   if {kind,typ}!={'via','pad'} and not kind==typ=='via':continue
  if D<1e-7:continue
  seg=sh.shortest_line(g,h);c,e=map(np.array,seg.coords)
  u=(c-e)/D
  project=r+w+(.5 if typ=='edge' else .15)
  if n==nn:project=r+w if typ=='pad' else .45
  profile=project
  if typ=='pad' and ll==-1:
   if kind=='track':profile=max(profile,r+.2)
   elif s.GetAttribute()==k.PAD_ATTRIB_NPTH:project=r+.25;profile=max(project,.601)
  if {kind,typ}=={'via','track'}:profile=max(profile,(w if kind=='via' else r)+.354)
  if kind==typ=='via':profile=max(profile,.454 if n==nn else .70)
  if D-profile>.64:continue


  if n==nn and typ=='pad' and D<r+w:continue
  if kind=='via' and typ=='pad' and ll==-1 and n!=nn:profile=max(profile,.60)
  slack=None
  penalty=90000 if typ=='pad' and ll==-1 and kind=='track' else 220
  for target,price in [(min(project+.00002,D),8000),(profile+.00005,penalty)]:
   if price!=8000 and profile==project:continue
   deficit=target-D
   if deficit>0:
    slack=var(0,deficit+.000001,price)
    risks.append((slack,n,nn,kind,typ,D,target,price))
   else:slack=None
   for p,m in pts:
    for q,a in other or [(e,None)]:
     co=merge(pointco(p,m,*u),pointco(q,a,*(-u)))
     if slack is not None:co[slack]=1
     ge(co,target-np.dot(u,np.subtract(p,q)))

   if project==profile:break
print(len(cost),len(eq),len(risks),flush=True)
xs=[];ys=[];cs=[]
for i,(line,y) in enumerate(eq):
 for j,c in line.items():
  if c:xs.append(i);ys.append(j);cs.append(-c)
A=coo_matrix((cs,(xs,ys)),shape=(len(eq),len(cost))).tocsc()
limit=np.array([-y for _,y in eq])
sol=linprog(cost,A_ub=A,b_ub=limit,bounds=bounds,method='highs',options=dict(threads=1))
print(sol.message,flush=True)
assert sol.success and np.max(A@sol.x-limit)<1.e-6
with open('Marges.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net Voisin Type Objet Initial Cible Poids Deficit'.split())
 for j,*a in risks:w.writerow([*a,sol.x[j]])
def delta(m):return np.array([sol.x[j] for j in m])
moved=Counter()
for t in tracks:
 a=ats[t.m_Uuid.AsString()];p=xy(t.GetStart());q=xy(t.GetEnd())
 if all(max(abs(delta(m)))<.5e-6 for m in a):continue
 if t.GetNetname().startswith('USB_'):print('Différentiel',t.GetNetname(),p,q,delta(a[0]),delta(a[-1]))
 if len(a)==1:t.SetPosition(pt(*(p+delta(a[0]))))
 else:t.SetStart(pt(*(p+delta(a[0]))));t.SetEnd(pt(*(q+delta(a[1]))))
 moved[t.GetNetname()]+=1
print(moved)
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H301')
b.BuildConnectivity();save(b)
