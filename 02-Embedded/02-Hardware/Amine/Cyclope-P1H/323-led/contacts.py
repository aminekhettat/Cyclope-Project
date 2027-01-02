"""Contrôle du recouvrement par anneau et des zones incluant les pistes explicites."""
from base import *
sys.path.insert(0,'../156-distribution')
from cuivre4 import Point,LineString,sh,copper
from collections import Counter
def analyse(d):
 b=k.LoadBoard(str(d/'Cyclope.kicad_pcb'))
 vias=[];tracks=[];meta=[];contacts={}
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA):vias.append(t);continue
  tracks.append(LineString([xy(t.GetStart()),xy(t.GetEnd())]))
  meta.append((t.GetNetname(),t.m_Uuid.AsString(),t.GetWidth()/2e6))
 tree=sh.STRtree(tracks)
 for v in vias:
  p=Point(xy(v.GetPosition()));n=v.GetNetname();r=v.GetWidth(0)/2e6
  assert v.GetDrill()==200000 and all(v.GetWidth(l)==v.GetWidth(0) for l in [2,4,6])
  for i in tree.query(p.buffer(.65)):
   net,id,w=meta[i];dist=p.distance(tracks[i])
   if n==net and dist<=r+w:contacts[v.m_Uuid.AsString(),id]=(n,r+w-dist,dist,r)
 assert len(vias)==318
 return b,contacts
a,A=analyse(src);b,B=analyse(dest)
perdus=A.keys()-B.keys()
for vid,tid in sorted(perdus):print("Contact supprimé",vid,tid,A[vid,tid])
with open('Contacts.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Via Piste Net Recouvrement_initial_mm Recouvrement_mm Axe_mm Rayon_mm'.split())
 for key in sorted(A.keys()&B.keys()):w.writerow([*key,A[key][0],A[key][1],*B[key][1:]])
print('Contacts',len(A),len(B),min(v[1] for v in B.values()),'hors axe',sum(v[2]>v[3] for v in B.values()),flush=True)
with open('Plans.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net Couche Avant_mm2 Apres_mm2 Variation_mm2 Ilots_avant Ilots_apres'.split())
 for n,l in [('V33',2),('GND',1)]:
  x,y=[copper(q,n)[0][l] for q in (a,b)]
  w.writerow([n,l,x.area,y.area,y.area-x.area,len(sh.get_parts(x)),len(sh.get_parts(y))])
assert not perdus, "Revoir tout contact perdu"
