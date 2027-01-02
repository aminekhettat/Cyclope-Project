"""Chemins polygonaux sur le cuivre rempli pour boucles locales, sans impédance de boîtier."""
import sys
sys.path.insert(0,'../334-cuivre')
import extraction as e
from extraction import *
from scipy.spatial import cKDTree
from scipy.sparse.csgraph import dijkstra
e.prefix=''
b=k.LoadBoard('../333-angle/Correction/Cyclope.kicad_pcb')
loops=[
 ('Entree','VSYS','U3.10','U3.8',['C7','C5','C6']),
 ('Sortie','V33','U3.6','U3.8',['C8','C9','C10','C11']),
 ('Radio','V33','U4.2','U4.1',['C12','C22','C21','C113']),
 ('IO','DOVDD','J2.14','J2.10',['C19','C152']),
 ('Analogique','AVDD','J2.21','J2.23',['C17','C154']),
 ('Coeur','DVDD','J2.15','J2.10',['C18','C156']),
 ('XCLK','DOVDD','U161.5','U161.3',['C161'])]
tasks=defaultdict(list)
for label,net,p,gnd,caps in loops:
 for cap in caps:
  tasks[net].append((label,cap,'aller',cap+'.1',p))
  tasks['GND'].append((label,cap,'retour',gnd,cap+'.2'))
tasks['LX1'].append(('Commutation','L1','aller','U3.9','L1.1'))
tasks['LX2'].append(('Commutation','L1','retour','L1.2','U3.7'))
rows=[]
for net,work in tasks.items():
 area,holes,pads=copper(b,net)
 terms={s for r in work for s in r[-2:]}
 pos={s:(*xy0,j) for s in terms for j,g in pads[s] for xy0 in [tuple(g.centroid.coords[0])]}
 assert set(pos)==terms,(net,terms-pos.keys())
 def point(x,y,j):return (round(x,6),round(y,6),j)
 pos={s:point(*p) for s,p in pos.items()}
 verts=set(pos.values());edges=[]
 for hole in holes:
  ring=[point(*hole.centroid.coords[0],j) for j in range(4)]
  verts.update(ring)
  edges.extend(zip(ring,ring[1:],(.13,.74,.13)))
 for t in b.GetTracks():
  if t.GetNetname()==net and not isinstance(t,k.PCB_VIA):
   for p in (t.GetStart(),t.GetEnd()):verts.add(point(*xy(p),layers.index(t.GetLayer())))
   a,z=map(lambda p:np.array(xy(p)),(t.GetStart(),t.GetEnd()))
   for p in np.linspace(a,z,1+math.ceil(math.dist(a,z)/.18)):verts.add(point(*p,layers.index(t.GetLayer())))
 for j,cu in enumerate(area):
  if cu.is_empty:continue
  # Compléter les plans par un échantillonnage, jamais de liaison à travers une découpe.
  filled=sh.union_all([cu,*holes])
  sh.prepare(filled)
  if cu.area>0:
   u,v=np.meshgrid(np.arange(76.5,128,.20),np.arange(63,83.45,.20))
   valid=sh.contains_xy(filled,u,v)
   verts.update(point(x,y,j) for x,y in zip(u[valid],v[valid]))
  local=sorted(v for v in verts if v[2]==j)
  if len(local)<2:continue
  coords=np.array(local)[:,:2]
  pairs=cKDTree(coords).query_pairs(.45,output_type='ndarray')
  if len(pairs):
   keep=sh.covers(filled,sh.linestrings(coords[pairs]))
   edges.extend((local[a],local[z],math.dist(local[a],local[z])) for a,z in pairs[keep])
  for t in b.GetTracks():
   if t.GetNetname()!=net or t.GetLayer()!=layers[j] or isinstance(t,k.PCB_VIA):continue
   p,q=[point(*xy(v),j) for v in [t.GetStart(),t.GetEnd()]]
   if math.dist(p,q)>.45:edges.append((p,q,math.dist(p,q)))
 v=sorted(verts);id={p:i for i,p in enumerate(v)}
 x,y,w=zip(*((id[p],id[q],r) for p,q,r in edges))
 graph=coo_matrix((w,(x,y)),shape=(len(v),len(v))).tocsr()
 for label,cap,side,start,end in work:
  s=id[pos[start]];z=id[pos[end]]
  dist,prev=dijkstra(graph,directed=False,indices=s,return_predecessors=True)
  assert math.isfinite(dist[z]),(net,start,end)
  path=[z]
  while path[-1]!=s:path.append(prev[path[-1]])
  for step,node in enumerate(reversed(path)):rows.append([label,cap,side,net,start,end,step,*v[node]])
 print(net,len(v),len(work),flush=True)
save('Chemins','Boucle Composant Sens Net Debut Fin Ordre X_mm Y_mm Couche',rows)
