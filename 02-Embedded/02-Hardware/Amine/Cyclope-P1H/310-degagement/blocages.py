"""Voisins opposés à l'augmentation des anneaux à diamètre de perçage constant."""
from base import *
sys.path.insert(0,'../156-distribution')
from cuivre4 import sh,Point,LineString,poly
from collections import Counter
b=k.LoadBoard(str(dest/'Cyclope.kicad_pcb'))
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
with open('Voisins.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net X Y Diametre Cible Obstacle Type Objet Delta_um'.split())
 for n,g,r in sorted(via,key=lambda z:(z[2],z[0],z[1].x)):
  if r>=.25:continue
  j=0
  for i in tree.query(g,predicate='dwithin',distance=.85):
   nn,h,a,k1,l=obs[i]
   if n==nn and k1!='pad':continue
   espace=.5 if k1=='bord' else .15 if n!=nn else 0
   jeu=g.distance(h)-espace-r-.025-a
   if jeu>=-1e-6:continue
   types[r*2,k1]+=1;j+=1
   w.writerow([n,g.x,g.y,2*r,2*r+.05,nn,k1,l,round(jeu*1000,3)])
  if j==0:w.writerow([n,g.x,g.y,2*r,2*r+.05,'','libre','',''])
print(types)
