"""Présélection des retours sur la même couche par continuité des axes."""
from largeur import *
from collections import defaultdict
b=k.LoadBoard('KiCad/Cyclope.kicad_pcb')
adj=defaultdict(list);vias={};through=defaultdict(set)
for t in b.GetTracks():
 n=t.GetNetname()
 if n in ('V33','GND'):continue
 if isinstance(t,k.PCB_VIA):
  vias[n,xy(t.GetPosition())]=t
  continue
 l=t.GetLayer();a,z=map(xy,(t.GetStart(),t.GetEnd()))
 adj[n,l,a].append((z,t));adj[n,l,z].append((a,t))
 through[n,a].add(l);through[n,z].add(l)
rows=[]
for (n,start),v in vias.items():
 if len(through[n,start])!=2:continue
 for l in through[n,start]:
  if len(adj[n,l,start])!=1:continue
  p=start;previous=None;path=[]
  while True:
   opts=[(q,t) for q,t in adj[n,l,p] if q!=previous]
   if len(opts)!=1:break
   previous,(p,t)=p,opts[0];path.append(t)
   if (n,p) in vias:break
  if (n,p) not in vias or p<=start or len(through[n,p])!=2 or len(adj[n,l,p])!=1:continue
  if through[n,p]!=through[n,start]:continue
  other,=through[n,p]-{l}
  # Essai en ligne droite, avec contrôle des obstacles sur la couche d’origine.
  width=max(t.GetWidth() for t in path)/1e6
  line=LineString([start,p]);obstacles=[]
  for t in b.GetTracks():
   if t.GetNetname()==n or not t.IsOnLayer(other):continue
   geometry=Point(xy(t.GetPosition())) if isinstance(t,k.PCB_VIA) else LineString([xy(t.GetStart()),xy(t.GetEnd())])
   distance=geometry.distance(line)-(t.GetWidth(other) if isinstance(t,k.PCB_VIA) else t.GetWidth())/2e6-width/2
   if distance<.15:obstacles.append(t.GetNetname())
  for f in b.GetFootprints():
   for pad in f.Pads():
    if pad.GetNetname()==n or not pad.IsOnLayer(other):continue
    q=k.SHAPE_POLY_SET();pad.TransformShapeToPolygon(q,other,0,500,k.ERROR_OUTSIDE)
    if any(s.distance(line)-width/2<.15 for s in poly(q)):obstacles.append(f.GetReference()+'.'+pad.GetNumber())
  rows.append([n,b.GetLayerName(other),b.GetLayerName(l),*start,*p,round(sum(t.GetLength() for t in path)/1e6,4),round(line.length,4),len(obstacles),' '.join(sorted(set(obstacles)))])
with open('Detours.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n');w.writerow('Reseau Origine Transit X1 Y1 X2 Y2 Longueur_mm Direct_mm Obstacles Detail'.split())
 w.writerows(sorted(rows,key=lambda a:(a[-2],a[7])))
