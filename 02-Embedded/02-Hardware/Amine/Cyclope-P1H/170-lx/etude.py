"""Tester les résistances et les distances sur des copies en mémoire."""
from lx import *
import math
from itertools import product
def route(b,variant):
 if variant=='H164':return
 for t in b.GetTracks():
  n=t.GetNetname()
  if n not in nets:continue
  p,q=xy(t.GetStart()),xy(t.GetEnd())
  assert p[0]>q[0] and t.GetLayer()==k.F_Cu
  i=nets.index(n)
  seg=0 if p[0]==116.8 else (2 if q[0]==115 else 1)
  if variant=='Large':
   t.SetWidth(460000);continue
  if variant=='Axes':
   width=[[.44,.28,.28],[.44,.32,.32]][i][seg]
  else:
   x,y,d,e,widths=[
     (115.54,77.435,115.71,77.265,[.42,.30,.34]),
     (115.60,78.475,115.825,78.70,[.44,.39,.39])][i]
   if variant=='Modere':
    widths=[[.32,.27,.30],[.32,.32,.32]][i]
   if variant=='Prudent':
    x,y,d,e,widths=[(115.49,77.40,115.64,77.25,[.30,.24,.28]),
                    (115.57,78.485,115.785,78.70,[.31,.32,.32])][i]
   points=[(116.8,e),(d,e),(x,y),(115,y)]
   t.SetStart(k.VECTOR2I(*map(k.FromMM,points[seg])))
   t.SetEnd(k.VECTOR2I(*map(k.FromMM,points[seg+1])))
   width=widths[seg]
  t.SetWidth(k.FromMM(width))
def distances(b):
 protected=['RESETB','ARM_N','FB','SDA','PG_MR','GND','V33','VSYS']
 # Distances aux autres pistes, pastilles et vias au recto. Plans internes exclus.
 geom={n:copper(b,n)[0][0] for n in nets}
 refs={n:copper(b,n)[0][0] for n in protected}
 for n in nets:
  tracks=[t for t in b.GetTracks() if t.GetNetname()==n]
  length=sum(t.GetLength()/1e6 for t in tracks)
  yield [n,length,geom[n].area,*[geom[n].distance(v) for v in refs.values()]]
def comparaison():
 with open('Distances.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow('Version Net Longueur_mm Surface_mm2 RESETB ARM_N FB SDA PG_MR GND V33 VSYS'.split())
  for version in ['H164','Large','Axes','Decale','Modere','Prudent']:
   b=load(base)
   route(b,version)
   for line in distances(b):
    w.writerow([version,*line]);print(version,line[0],*[round(x,4) for x in line[1:]])
if __name__=='__main__':comparaison()
