"""Comparer les angles intérieurs aux jonctions de même couche ayant des extrémités communes."""
from base import *
from collections import defaultdict, Counter
from itertools import combinations
from math import hypot,acos,degrees
def catalogue(d):
 b=k.LoadBoard(str(d/'Cyclope.kicad_pcb'));s=defaultdict(list);a={};coords={}
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA):continue
  p=xy(t.GetStart());q=xy(t.GetEnd())
  for i,j in ((p,q),(q,p)):
   x,y=j[0]-i[0],j[1]-i[1];r=hypot(x,y)
   if r>0:s[t.GetNetname(),t.GetLayer(),i].append((t.m_Uuid.AsString(),x/r,y/r))
 for (n,l,p),seg in s.items():
  for (i,x,y),(j,u,v) in combinations(seg,2):
   key=(n,l,*sorted([i,j]))
   a[key]=round(degrees(acos(min(1,max(-1,x*u+y*v)))),3)
   coords[key]=p
 return a,coords
a,_=catalogue(src);b,c=catalogue(dest)
print('Jonctions avant, après, disparues, nouvelles',len(a),len(b),len(a.keys()-b.keys()),len(b.keys()-a.keys()))
with open('Coudes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net Couche Segment1 Segment2 X Y Avant_deg Apres_deg'.split())
 for k in sorted(b,key=b.get):
  if abs(a.get(k,360)-b[k])<.01:continue
  w.writerow([*k,*c[k],a.get(k),b[k]])
  if b[k]<90 and b[k]<a.get(k,360):print('Aigu',k[:2],c[k],a.get(k),b[k])
