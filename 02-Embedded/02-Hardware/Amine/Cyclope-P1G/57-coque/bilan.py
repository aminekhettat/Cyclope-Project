"""Contrôle stationnaire indépendant par élimination des noeuds sans capacité."""
import sys,csv,numpy as np
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('coque57',288)
for x in a:
 i,h,f,o,r,t=[float(x[k]) for k in 'ibat h face option57 support amb'.split()]
 s=(102*18+102*31.4+31.4*18)*1e-6
 k=3 if o==2 else .2
 g=.8-.25*f
 # carte, point, avant, arrière, cellule
 m=np.diag([0,312e-6*h*g,(s-312e-6)*h*g,s*h*.75,0])
 for u,v,z in [(0,1,4+(4400/(3 if o else .026)+1200/k)/312),(1,2,8/k),(0,2,r),(0,4,55),(2,3,55),(4,3,9)]:
  w=np.eye(5)[u]-np.eye(5)[v]
  m+=np.outer(w,w)/z
 y=np.linalg.solve(m,[3.7*i-.22*i*i,0,0,0,.22*i*i])+t
 x['ecart_K']=round(max(abs(y[j]-x[n]) for j,n in enumerate('carte local57 faceavant facearriere cellule'.split())),5)
 x['surface']=max(x[n] for n in ('local57','faceavant','facearriere'))
assert max(x['ecart_K'] for x in a)<.1
with open('mesures.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
print('Ecart maximal',max(x['ecart_K'] for x in a))
for o in '012':
 for i in ['0.06','0.1','0.25']:
  b=[x for x in a if x['amb']=='35' and x['ibat']==i and x['option57']==o]
  print(o,i,*[round(max(x[k] for x in b),2) for k in ('carte','surface','cellule')])
