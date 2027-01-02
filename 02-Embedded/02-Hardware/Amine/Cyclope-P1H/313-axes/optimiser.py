"""Ajustement des axes sous contraintes de séparation à empilage et largeurs constants."""
from base import *
sys.path.insert(0,'../156-distribution')
from cuivre4 import sh,Point,LineString,poly
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix
from collections import defaultdict,Counter
b=build()
steps={};turns=[]
nodes={};cost=[];bounds=[];eq=[];meta=[];ats={};xys={}
def var(lo,hi,penalty):
 cost.append(penalty);bounds.append((lo,hi));return len(cost)-1
def ge(coeff,right):
 if not coeff:assert right<=1e-8
 else:eq.append((coeff,right))
def node(key,p,locked=False):
 if key not in nodes:
  moves=[]
  lim=0 if locked else .20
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
 locked=n in ('BAT','TS','DOVDD','IRQ') or t.IsLocked() or n.startswith('USB_') or n in ('DP','DM')
 if isinstance(t,k.PCB_VIA):
  m=node(t.m_Uuid.AsString(),p,locked)
  assert t.GetDrill()==200000
  levels=[]
  for size in range(t.GetWidth(0)+50000,500001,50000):
   j=var(0,1,-120 if size==450000 else -15)
   if levels:ge({levels[-1]:1,j:-1},0)
   levels.append(j)
  steps[len(meta)]=levels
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
  allow=min(.11,.155*length) if not locked and length>.18 else 0
  z=var(0,allow,32)
  turns.append((z,n,t.m_Uuid.AsString(),length))
  for vx,vy in [(dy,-dx),(-dy,dx)]:
   ge({a[0]:-vx,a[1]:-vy,d[0]:vx,d[1]:vy,z:1},0)
  ge({a[0]:-dx,a[1]:-dy,d[0]:dx,d[1]:dy},-.25*length)
mobiles={}
for f in b.GetFootprints():
 ref=f.GetReference()
 if ref in 'C20 R13 C25 C27 C31 C6 C26 R56 C2 C601 R21 C1 R36 R152 C11 R113'.split():
  assert not f.IsLocked(),ref
  m=node(ref,xy(f.GetPosition()))
  for j in m:bounds[j]=(-.065,.065);cost[j+1]=20
  mobiles[ref]=m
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
  fp=mobiles.get(s.GetParentFootprint().GetReference()) if typ=='pad' else None
  D=g.distance(h)
  if n==nn:
   if D<=r+w+.0001:
    if typ=='pad':
     for p,m in pts:
      if h.distance(Point(p))<=r+.0001:
       if fp:together(m,fp)
       elif kind=='via' or not h.contains(Point(p)):anchor(m)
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
       room=max(0,min(.08,(r+w-dist-.12)/1.415))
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
   elif s.GetAttribute()==k.PAD_ATTRIB_NPTH:project=max(.551,r+.25);profile=max(project,.601)
  if {kind,typ}=={'via','track'}:profile=max(profile,(w if kind=='via' else r)+.354)
  if kind==typ=='via':profile=max(profile,.455 if n==nn else .70)
  if D-profile>.64:continue
  radii=steps.get(i,[])+steps.get(j,[]) if (n!=nn or typ=='pad') else []

  if n==nn and typ=='pad' and D<r+w:continue
  if kind=='via' and typ=='pad' and ll==-1 and n!=nn:profile=max(profile,.60)
  slack=None
  for target,price in [(min(project+.00002,D) if D<project+.00002 else project+.00002,8000),(profile+.00001,200)]:
   if target==profile+.001 and profile==project and slack is not None:continue
   deficit=target-D
   if deficit>0:
    slack=var(0,deficit+.000001,price)
    risks.append((slack,n,nn,kind,typ,D,target,price))
   else:slack=None
   for p,m in pts:
    for q,a in other or [(e,fp)]:
     co=merge(pointco(p,m,*u),pointco(q,a,*(-u)))
     if price==8000:
      for level in radii:co[level]=-.025
     if slack is not None:co[slack]=1
     ge(co,target-np.dot(u,np.subtract(p,q)))

   if project==profile:break
print(len(cost),len(eq),len(risks),flush=True)
xs=[];ys=[];cs=[]
for i,(line,y) in enumerate(eq):
 for j,c in line.items():
  if c:xs.append(i);ys.append(j);cs.append(-c)
A=coo_matrix((cs,(xs,ys)),shape=(len(eq),len(cost))).tocsc()
ints=np.zeros(len(cost))
for row in steps.values():ints[row]=1
limit=np.array([-y for _,y in eq])
sol=milp(cost,integrality=ints,bounds=Bounds(*zip(*bounds)),constraints=LinearConstraint(A*1000,-np.inf,limit*1000),options=dict(threads=1,time_limit=130,mip_rel_gap=.001))
print(sol.message,flush=True)
assert sol.x is not None and np.max(A@sol.x-limit)<1.e-6
with open('Angles.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net UUID Longueur_mm Lateral_mm'.split())
 for z,n,id,length in turns:
  if sol.x[z]>1.e-6:w.writerow([n,id,length,sol.x[z]])
sizes=Counter()
for i,row in steps.items():
 v=meta[i][-1]
 diameter=v.GetWidth(0)+50000*round(sum(sol.x[a] for a in row))
 v.SetWidth(diameter);sizes[diameter]+=1
print(sizes)
with open('Marges.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net Voisin Type Objet Initial Cible Poids Deficit'.split())
 for j,*a in risks:w.writerow([*a,sol.x[j]])
def delta(m):return np.array([sol.x[j] for j in m])
moved=Counter()
for t in tracks:
 a=ats[t.m_Uuid.AsString()];p=xy(t.GetStart());q=xy(t.GetEnd())
 if all(max(abs(delta(m)))<.5e-6 for m in a):continue
 if len(a)==1:t.SetPosition(pt(*(p+delta(a[0]))))
 else:t.SetStart(pt(*(p+delta(a[0]))));t.SetEnd(pt(*(q+delta(a[1]))))
 moved[t.GetNetname()]+=1
print(moved)
for ref,m in mobiles.items():
 d=pt(*delta(m))
 if d.x or d.y:
  print('Déplacement',ref,xy(d))
  b.FindFootprintByReference(ref).Move(d)
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H313')
b.BuildConnectivity();save(b)
