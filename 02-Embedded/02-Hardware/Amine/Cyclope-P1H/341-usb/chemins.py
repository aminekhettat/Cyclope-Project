"""Chemins par axe entre centres des contacts, traversées selon H233."""
import csv,math,heapq
from collections import defaultdict
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
axes=read('Axes');pads=read('Pads')
def coords(r,k=''):return tuple(float(r[x+k]) for x in 'XY')
zs={'F.Cu':0.,'In2.Cu':.87,'B.Cu':1.}
rows=[];details=[];branch=[];edges=[]
for card in ('H333',):
 adj=defaultdict(list);nodes=defaultdict(set);pins={}
 def add(a,b,kind,length,r=None):
  adj[a].append((b,kind,length,r));adj[b].append((a,kind,length,r))
 lines=[r for r in axes if r['Carte']==card]
 for r in lines:
  l=r['Couche'];n=r['Net']
  if l!='via':nodes[n,l].update((coords(r,'1'),coords(r,'2')))
 from projection import contacts
 mapping=contacts(lines,nodes,add,coords)
 for r in lines:
  l=r['Couche'];n=r['Net'];a,b=coords(r,'1'),coords(r,'2')
  if l=='via':
   ls=mapping[n,a]
   assert len(ls)==2,(a,ls)
   add((n,ls[0],a),(n,ls[1],a),'via',abs(zs[ls[0]]-zs[ls[1]]),r)
   continue
  length=math.dist(a,b)
  pts=sorted(p for p in nodes[n,l] if abs(math.dist(a,p)+math.dist(p,b)-length)<1e-10)
  assert pts[0]==a and pts[-1]==b
  for x,y in zip(pts,pts[1:]):add((n,l,x),(n,l,y),l,math.dist(x,y),r)
 for r in pads:
  if r['Carte']!=card:continue
  n,l,p=r['Net'],r['Couche'],r['Pin'];pins[p]=(n,p,coords(r))
  for x,y in nodes[n,l]:
   if float(r['Gauche'])<=x<=float(r['Droite']) and float(r['Haut'])<=y<=float(r['Bas']):
    add(pins[p],(n,l,(x,y)),'pad',math.dist((x,y),coords(r)))
  assert adj[pins[p]],p
 for res in ['R19','R20']:add(pins[res+'.1'],pins[res+'.2'],'R',0)
 for x,neighbors in adj.items():
  for y,k,d,r in neighbors:
   if x<y:edges.append([card,x[0],x[1],*x[2],y[1],*y[2],k,d,0 if k not in zs else float(r["Hors_halo_mm"])*d/float(r["L_mm"])])
 def route(p,q):
  serial=__import__('itertools').count();queue=[(0,next(serial),pins[p],[])];seen=set()
  while queue:
   cost,_,x,path=heapq.heappop(queue)
   if x in seen:continue
   seen.add(x)
   if x==pins[q]:return path
   for y,k,d,r in adj[x]:
    if y not in seen:heapq.heappush(queue,(cost+d,next(serial),y,path+[(x,y,k,d,r)]))
  raise ValueError((p,q))
 for side in 'AB':
  for idx,out,esd in [('6','U4.14','D1.1'),('7','U4.13','D2.1')]:
   pin='J1.'+side+idx
   legs=route(pin,out)
   assert sum(k=='R' for a,b,k,d,r in legs)==1
   def length(k):return sum(e[3] for e in legs if e[2]==k)
   total=sum(e[3] for e in legs)
   off=sum(float(r['Hors_halo_mm'])*d/float(r['L_mm']) for a,b,k,d,r in legs if k in zs)
   rows.append([card,pin,out,total,*(length(k) for k in zs),length("pad")+length("raccord"),length('via'),sum(e[2]=='via' for e in legs),off])
   def dist(p,q):return sum(e[3] for e in route(p,q))
   stub=(dist(pin,esd)+dist(esd,out)-total)/2
   branch.append([card,pin,esd,dist(pin,esd),dist(pin,esd)-stub,stub])
   for i,(a,b,k,d,r) in enumerate(legs):
    details.append([card,pin,i,k,a[1],*a[2],b[1],*b[2],d])
save('Trajets','Carte Contact Arrivee Total_mm F_mm In2_mm B_mm Pads_mm Vertical_mm Vias Sans_reference_mm',rows)
save('Etapes','Carte Contact Ordre Type Depart X1 Y1 Arrivee X2 Y2 L_mm',details)
save('Derivations','Carte Contact ESD Distance_mm Tronc_mm Branche_mm',branch)
save('Graphe','Carte Net Noeud1 X1 Y1 Noeud2 X2 Y2 Type D_mm Hors_mm',edges)
