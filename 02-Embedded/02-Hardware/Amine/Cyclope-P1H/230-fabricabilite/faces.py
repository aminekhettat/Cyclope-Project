"""Contrôle nominal sur les objets de cuivre internes après remplissage KiCad."""
import sys
sys.path.insert(0,'../179-diagonale')
from essai179 import *
from shapely.geometry import Point,LineString
from collections import Counter
b=load(Path('../227-sda/Liaisons'))
import csv
from itertools import combinations
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
def axe(x,y,d,e):
 return Point(x,y) if d==e else LineString([(x,y-(e-d)/2),(x,y+(e-d)/2)])
holes=[]
for f in b.GetFootprints():
 for pad in f.Pads():
  d,e=xy(pad.GetDrillSize())
  if not d:continue
  assert d==e or pad.GetOrientationDegrees()%180==0
  holes.append(('NPTH' if pad.GetAttribute()==k.PAD_ATTRIB_NPTH else 'PTH',pad.GetNetname(),f.GetReference(),*xy(pad.GetPosition()),d,e))
for t in b.GetTracks():
 if isinstance(t,k.PCB_VIA):holes.append(('via',t.GetNetname(),'',*xy(t.GetPosition()),t.GetDrill()/1e6,t.GetDrill()/1e6))
assert len(holes)==336
gaps=[];same=[]
for layer in [k.F_Cu,k.In1_Cu,k.In2_Cu,k.B_Cu]:
 name=b.GetLayerName(layer)
 lines=[(t.GetNetname(),LineString([xy(t.GetStart()),xy(t.GetEnd())]),t.GetWidth()/2e6,t.m_Uuid.AsString()) for t in b.GetTracks() if not isinstance(t,k.PCB_VIA) and t.IsOnLayer(layer)]
 if not lines:continue
 if layer in [k.F_Cu,k.B_Cu]:
  for typ,net,ref,x,y,d,e in holes:
   axis=axe(x,y,d,e)
   dist,n,key=min((axis.distance(g)-rad-d/2,n,key) for n,g,rad,key in lines if n!=net or not net)
   target=.28 if typ=='PTH' else .2
   gaps.append([name,typ,ref,x,y,net,n,key,round(dist,6),target,round(dist-target,6)])
 # Indice de gravure seulement. Exclure les segments successifs et les recouvrements.
 for net in sorted(set(t[0] for t in lines)):
  for (_,g,r,u),(_,h,s,v) in combinations([t for t in lines if t[0]==net],2):
   dist=g.distance(h)-r-s
   if dist<=.000001 or dist>=.25-1e-8:continue
   p,q=sh.shortest_line(g,h).coords
   same.append([name,net,u,v,*p,*q,round(dist,6)])
save('Faces','Couche Type Ref X Y Net Autre UUID Jeu_mm Seuil_mm Marge_mm',gaps)
save('MemeNet','Couche Net UUID1 UUID2 X1 Y1 X2 Y2 Jeu_brut_mm',same)
print([(t,min(r[-3] for r in gaps if r[1]==t),sum(r[-1]<0 for r in gaps if r[1]==t)) for t in ('PTH','NPTH','via')])
print('candidats',Counter(r[0] for r in same))
# Rechercher un intervalle sans cuivre le long de la normale entre pistes.
# Les pastilles, vias, plans ou pistes raccordant les deux axes masquent
# de nombreux faux positifs issus de la segmentation des pistes.
byid={t.m_Uuid.AsString():t for t in b.GetTracks()}
filtered=[]
for lname,net in sorted(set((r[0],r[1]) for r in same)):
 layer=b.GetLayerID(lname)
 objs=[]
 for z in b.Zones():
  if z.IsOnLayer(layer) and z.GetNetname()==net:objs.extend(poly(z.GetFilledPolysList(layer)))
 for f in b.GetFootprints():
  for p in f.Pads():
   if not p.IsOnLayer(layer) or p.GetNetname()!=net:continue
   shape=k.SHAPE_POLY_SET();p.TransformShapeToPolygon(shape,layer,0,100,k.ERROR_INSIDE)
   objs.extend(poly(shape))
 for t in b.GetTracks():
  if t.IsOnLayer(layer) and t.GetNetname()==net:
   if isinstance(t,k.PCB_VIA):objs.append(Point(xy(t.GetPosition())).buffer(t.GetWidth(layer)/2e6,quad_segs=64))
   else:objs.append(LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6,quad_segs=64))
 copper=sh.union_all(objs)
 for row in same:
  if row[:2]!=[lname,net]:continue
  l=LineString([row[4:6],row[6:8]])
  gap=l.difference(copper).length
  if gap<.0002:continue
  def vec(uid):
   a=byid[uid].GetStart();b=byid[uid].GetEnd()
   return b.x-a.x,b.y-a.y
  ux,uy=vec(row[2]);vx,vy=vec(row[3])
  parallel=ux*vy==uy*vx
  overlap=0.
  if parallel:
   def ends(uid):
    t=byid[uid]
    return sorted((p.x*ux+p.y*uy)/1e6/(ux*ux+uy*uy)**.5 for p in (t.GetStart(),t.GetEnd()))
   a,c=ends(row[2]);d,e=ends(row[3])
   overlap=max(0,min(c,e)-max(a,d))
  filtered.append([*row,round(gap,6),int(parallel),round(overlap,6)])
save('Fentes','Couche Net UUID1 UUID2 X1 Y1 X2 Y2 Jeu_brut_mm Vide_mm Parallele Recouvrement_mm',filtered)
print(len(filtered),Counter(r[1] for r in filtered),sum(r[-1]>0 for r in filtered))
