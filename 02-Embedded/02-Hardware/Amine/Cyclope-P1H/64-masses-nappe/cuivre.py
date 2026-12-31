"""Lecture seule de P1E. Chemins par les extrémités, pastilles équipotentielles."""
import pcbnew as k,math,csv,heapq
from collections import defaultdict
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
def coord(pt):return tuple(k.ToMM(pt))
def measure(net,pin,tp,c):
 graph=defaultdict(list)
 pads=[(f.GetReference()+'.'+p.GetNumber(),p) for f in b.GetFootprints() for p in f.Pads() if p.GetNetname()==net]
 ts=[t for t in b.GetTracks() if t.GetNetname()==net]
 assert not any(z.GetNetname()==net for z in b.Zones())
 def add(u,v,length=0,n=0):
  graph[u].append((length,n,v))
  graph[v].append((length,n,u))
 via=set()
 for t in ts:
  if isinstance(t,k.PCB_VIA):
   via.add(coord(t.GetStart()))
   continue
  assert k.ToMM(t.GetWidth())==.13
  for pt in (t.GetStart(),t.GetEnd()):
   u=(*coord(pt),t.GetLayer())
   for name,p in pads:
    if p.IsOnLayer(t.GetLayer()) and p.HitTest(pt):add(u,name)
  u=(*coord(t.GetStart()),t.GetLayer())
  v=(*coord(t.GetEnd()),t.GetLayer())
  add(u,v,math.dist(u,v))
 # Raccordements en T des segments sur une même couche.
 for t in ts:
  if isinstance(t,k.PCB_VIA):continue
  u=(*coord(t.GetStart()),t.GetLayer())
  v=(*coord(t.GetEnd()),t.GetLayer())
  for w in list(graph):
   if isinstance(w,tuple) and w[2]==u[2] and w not in (u,v) and abs(math.dist(u,w)+math.dist(w,v)-math.dist(u,v))<.000002:
    add(u,w,math.dist(u,w))
    add(w,v,math.dist(w,v))
 for pos in via:
  points=[p for p in graph if isinstance(p,tuple) and p[:2]==pos]
  for u in points[1:]:add(u,points[0],0,1)
 def path(start,end):
  q=[(0,0,0,start)]
  seen=set()
  i=0
  while q:
   d,v,_,u=heapq.heappop(q)
   if u in seen:continue
   if u==end:return d,v
   seen.add(u)
   for dl,dv,w in graph[u]:
    i+=1
    heapq.heappush(q,(d+dl,v+dv,i,w))
  raise ValueError((net,start,end,sorted(x for x in seen if isinstance(x,str))))
 for label in [next(n for n,p in pads if n.startswith('U1.')),tp+'.1',c+'.1']:
  length,vias=path(label,'J2.'+pin)
  for thickness in (.018,.035):
   # 1.724e-5 ohm mm à 20°C. Épaisseur uniforme hypothétique.
   rho=1.724e-5*(1+.00393*50)
   yield [net,label,'J2.'+pin,round(length,5),vias,len(via),thickness*1000,*[round(1000*rho*length/(w*thickness),4) for w in (.13,.25,.4)]]
with open('cuivre.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Net Départ Arrivée Longueur_mm Vias_chemin Vias_réseau Cu_um R130_mohm R250_mohm R400_mohm'.split())
 for p in [('VIO','11','TP14','C19'),('V28','4','TP15','C17'),('V15','10','TP16','C18')]:w.writerows(measure(*p))
