"""Chemins RUN dans le graphe discret de la carte. Pas de délai de porte."""
import csv,math,heapq
from collections import defaultdict
edges=defaultdict(list)
def edge(a,b,length,via=0):
 edges[a].append((b,length,via));edges[b].append((a,length,via))
for line in open('pistes.txt'):
 op,n,*args=line.split()
 if n!='RUN':continue
 if op=='V':
  x,y=map(int,args)
  for z in range(3):
   for j in range(z):edge((x,y,z),(x,y,j),0,1)
 else:
  z,x,y,u,v,w=map(int,args);assert w==130
  steps=max(abs(u-x),abs(v-y))
  dx,dy=(u-x)//steps,(v-y)//steps
  for i in range(steps):
   edge((x,y,z),(x+dx,y+dy,z),.05*math.hypot(dx,dy))
   x+=dx;y+=dy
  assert (x,y)==(u,v)
def shortest(src):
 q=[(0.,0,src)];d={}
 while q:
  l,v,p=heapq.heappop(q)
  if p in d:continue
  d[p]=(l,v)
  for end,length,via in edges[p]:
   heapq.heappush(q,(l+length,v+via,end))
 return d
paths=shortest((486,308,1))
assert len(paths)==len(edges)
with open('TrajetsRUN.csv','w') as f:
 out=csv.writer(f,delimiter=';',lineterminator='\n')
 out.writerow(['Départ','Arrivée','Longueur_pistes_mm','Vias','Délai_ps_avec_1_mm_par_via_et_0.15_mm_par_ps'])
 for name,p in [('TP25.1',(455,308,1)),('R40.1',(476,269,1)),('U161.2',(64,225,0)),('U110.6',(991,120,0))]:
  length,v=paths[p]
  out.writerow(['U601.5',name,round(length,3),v,round((length+v)/.15,1)])
