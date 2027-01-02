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
 def endpoint(net,prefix):
  p,=[key for key,v in pins.items() if v[0]==net and key.startswith(prefix)]
  return p
 def extract(n,p,q):
  legs=route(p,q)
  assert all(a[0]==b[0]==n for a,b,*_ in legs)
  lengths=[sum(e[3] for e in legs if e[2]==k) for k in [*zs,"pad","via"]]
  lengths[3]+=sum(e[3] for e in legs if e[2]=="raccord")
  off=sum(float(r['Hors_halo_mm'])*d/float(r['L_mm']) for a,b,k,d,r in legs if k in zs)
  rows.append([n,p,q,sum(lengths),*lengths,sum(e[2]=='via' for e in legs),off])
  return sum(lengths)
 video=['D'+str(i) for i in range(8)]+['PCLK','HREF','VSYNC']
 for n in video:
  t=endpoint(n,'U9');a=endpoint('A_'+n,'U9')
  assert t.split('.')[0]==a.split('.')[0]
  extract('A_'+n,endpoint('A_'+n,'J2.'),a)
  extract(n,t,endpoint(n,'U4.'))
 for n,p,q in [('MCLK_ESP','U4.19','U161.1'),('DRV','U161.4','R32.1'),('MCLK','R32.2','J2.12'),('SIO_C','U4.23','J2.20'),('SIO_D','U4.22','J2.22')]:
  extract(n,p,q)
assert len(rows)==len(set(r[0] for r in rows))==27
save('Trajets','Net Depart Arrivee Total_mm F_mm In2_mm B_mm Pads_mm Vertical_mm Vias Hors_halo_mm',rows)
d={r[0]:r[3] for r in rows}
def total(n):return d[n]+d['A_'+n]
delta=max(abs(total(n)-total('PCLK')) for n in video)
# Enveloppe indépendante des couches, 5 à 7 ps/mm, sans nappe.
diff=[]
for n in video:
 lo,hi=(0,0) if n=='PCLK' else (5*total(n)-7*total('PCLK'),7*total(n)-5*total('PCLK'))
 diff.append([n,total(n),total(n)-total('PCLK'),lo,hi])
save('Vol','Net Somme_mm Delta_mm Min_ps Max_ps',diff)
worst=max(max(abs(r[-1]),abs(r[-2])) for r in diff)/1000
hist=read('../95-video/temps')
assert len(hist)==216
output=[]
for freq in ('10','12','24','40'):
 cases=[r for r in hist if r['MHz']==freq]
 valid=[float(r['reserve_ns']) for r in cases if r['reserve_ns']!='']
 assert len(cases)==54 and len(valid)==48
 output.append([freq,len(cases)-len(valid),min(valid),worst,min(valid)-worst,sum(v>worst for v in valid)])
save('Stress','PCLK_MHz Invalides ReserveH95_ns Penalite_ns Solde_ns Positifs',output)
r=[]
for pf in [30,100,200,250,400]:
 for ohm in [1485,1515]:
  tr=math.log(7/3)*pf*ohm*.001
  r.append([pf,ohm,tr,300-tr,1000-tr,2.884/ohm*1e3])
save('SCCB','Charge_pF R_ohm Montee_ns Marge300_ns Marge1000_ns I0_mA',r)
print(delta,worst,output)
