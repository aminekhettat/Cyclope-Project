"""Sections de dessin et criblage de continuité pour chaque paire de bornes."""
from extraction import *
from collections import Counter
import extraction
extraction.prefix=''
b=k.LoadBoard('../333-angle/Correction/Cyclope.kicad_pcb')
assert b.GetCopperLayerCount()==4
assert len(list(b.GetFootprints()))==166
layernames=['F','In1','In2','B']
runs=[];contacts=[];sections=[];path=[]
for net,tests in cases.items():
 area,holes,pads=copper(b,net)
 for j,l in enumerate(layers):
  seg=[(t.GetWidth()/1e6,t.GetLength()/1e6,*xy(t.GetStart()),*xy(t.GetEnd())) for t in b.GetTracks() if t.GetNetname()==net and not isinstance(t,k.PCB_VIA) and t.GetLayer()==l]
  if not seg and area[j].is_empty:continue
  w=min(seg)[0] if seg else 0
  for s in seg:runs.append([net,layernames[j],*s,.8*s[0]])
  sections.append([net,layernames[j],area[j].area,len(seg),sum(t[1] for t in seg),w,.8*w,sum(t[1] for t in seg if t[0]==w),len(holes)])
 for key,a,z in tests:
  for name in (a+' '+z).split():
   for l,g in pads[name]:
    q=g.minimum_rotated_rectangle.exterior.coords
    w=min(math.dist(x,y) for x,y in zip(q,q[1:]))
    contacts.append([net,key,name,layernames[l],g.area,w,w*.8])
 # Continuité horizontale du cuivre avant perçage. Les tubes sont vérifiés séparément.
 # Le critère est une section équivalente de feuille, en mil², sur chaque couche.
 filled=[sh.union_all([s,*holes]) for s in area]
 for fab in ('J','P'):
  th=[30,14 if fab=='J' else 30,14 if fab=='J' else 30,30]
  prev={port:0 for port,_,_ in tests}
  for sec in (1,2,3,4,5,6,7,8,9,10,12,15,20,25,30,40,50,70,100):
   if all(v<0 for v in prev.values()):break
   graph=defaultdict(set)
   for j,s in enumerate(filled):
    rad=sec*.0254**2*1000/(1.6*th[j])
    parts=list(sh.get_parts(s.buffer(-rad,quad_segs=8)))
    if not parts:continue
    index=sh.STRtree(parts)
    def join(name,shape):
     for i in index.query(shape,predicate='intersects'):
      p=(j,int(i));graph[p].add(name);graph[name].add(p)
    for n,hole in enumerate(holes):join(n,hole)
    for name in {n for _,a,z in tests for n in (a+' '+z).split()}:
     for l,g in pads[name]:
      if j==l:join(name,g)
   for port,a,z in tests:
    if prev[port]<0:continue
    seen=set();todo=[a.split()[0]]
    while todo:
     x=todo.pop()
     if x not in seen:seen.add(x);todo.extend(graph[x]-seen)
    if not set((a+' '+z).split())<=seen:
     path.append([fab,net,port,prev[port],sec]);prev[port]=-1
    else:prev[port]=sec
  for port,val in prev.items():
   if val>=0:path.append([fab,net,port,val,''])
print('sections',len(sections),'trajets',len(path),'terminaux',len(contacts))
assert len(path)==54
save('Segments','Net Couche Largeur_mm Longueur_mm X1 Y1 X2 Y2 Largeur80_mm',runs)
save('Bornes','Net Port Pastille Couche Aire_mm2 Petit_cote_mm Petit_cote80_mm',contacts)
save('Couches','Net Couche Cuivre_mm2 Troncons Longueur_mm Largeur_min_mm Largeur80_mm Longueur_etroite_mm Trous',sections)
save('Passages','Hypothese Net Port Continu_mil2 Premiere_rupture_mil2',path)
