"""Recherche de chocs entre deux fils soumis à des déplacements opposés."""
from pathlib import Path
from itertools import combinations
src=Path('passage.py').read_text()
exec(src[:src.index("with open('passage'")])
assert suffixe=='b'
with open('relatif'+lot+'.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['axe','amplitude_par_fil_mm','fil_positif','signal_positif','fil_négatif','signal_négatif','contact'])
 for axis,v in zip('XYZ',[(1,0,0),(0,1,0),(0,0,1)]):
  for amp in [.10,.125,.15,.175,.2,.225,.25]:
   model={}
   for j,n in enumerate(wires):
    a,c=map(centre,joints(j)[:2])
    pts=verts(n)
    delta=[Vector(v)*(amp*facteur(p,a,c)) for p in pts]
    for sign in (-1,1):
     model[n,sign]=tree(n,[p+sign*d for p,d in zip(pts,delta)])
   for pair in combinations(range(len(wires)),2):
    for i,j in (pair,pair[::-1]):
     n,m=wires[i],wires[j]
     hit=bool(model[n,1].overlap(model[m,-1]))
     w.writerow([axis,amp,n,links[i]['Signal'],m,links[j]['Signal'],int(hit)])
