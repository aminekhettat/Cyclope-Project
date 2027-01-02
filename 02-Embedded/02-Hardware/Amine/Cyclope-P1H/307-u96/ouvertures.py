"""Voisins opposés à l'augmentation des anneaux à diamètre de perçage constant."""
from base import *
sys.path.insert(0,'../156-distribution')
from cuivre4 import sh,Point,LineString,poly
from collections import Counter
b=k.LoadBoard(str(src/'Cyclope.kicad_pcb'))
via=[];obs=[]
for t in b.GetTracks():
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  g=Point(xy(t.GetPosition()));r=t.GetWidth(0)/2e6
  via.append((n,g,r));obs.append((n,g,r,'via',''))
 else:obs.append((n,LineString([xy(t.GetStart()),xy(t.GetEnd())]),t.GetWidth()/2e6,'piste',t.GetLayer()))
for f in b.GetFootprints():
 for pad in f.Pads():
  p=k.SHAPE_POLY_SET();pad.TransformShapeToPolygon(p,f.GetLayer(),0,500,k.ERROR_OUTSIDE)
  for g in poly(p):obs.append((pad.GetNetname(),g,0,'pad',f.GetReference()+'-'+pad.GetNumber()))
for t in b.GetDrawings():
 if t.GetLayer()==k.Edge_Cuts:obs.append(('@',LineString([xy(t.GetStart()),xy(t.GetEnd())]),0,'bord',''))
tree=sh.STRtree([o[1] for o in obs]);types=Counter()
# Rechercher un centre admissible sans déplacer les pistes voisines, pour cibler les reprises.
from shapely.ops import nearest_points
with open('Ouvertures.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net X Y D Cible X2 Y2 Deplacement Autres_couches'.split())
 for n,g,r in sorted(via,key=lambda z:(z[2],z[0],z[1].x)):
  if r>=.25:continue
  ids=list(tree.query(g.buffer(1.7)))
  for new in ([.25,.225] if r<.225 else [.25]):
   valid=g.buffer(.8,quad_segs=32);own=[]
   for i in ids:
    nn,h,a,typ,l=obs[i]
    if n==nn:
     if typ=='via' and h.equals(g):continue
     if typ=='piste':
      if g.distance(h)<r+a:own.append((h,a,l))
      continue
     margin=.01 if typ=='pad' else .06
    else:margin=.5 if typ=='bord' else .15
    gap=new+a+margin
    if typ=='via' and n!=nn:gap=max(gap,min(.700,g.distance(h)))
    if h.distance(g)>.8+gap:continue
    valid=valid.difference(h.buffer(gap+.0004,quad_segs=48))
    if valid.is_empty:break
   if valid.is_empty:continue
   p=nearest_points(g,valid)[1]
   missing=sorted({l for h,a,l in own if p.distance(h)>new+a-.1})
   w.writerow([n,g.x,g.y,r*2,new*2,round(p.x,6),round(p.y,6),round(g.distance(p),6),missing])
