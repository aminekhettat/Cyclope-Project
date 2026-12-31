"""Distance de chaque fil à chaque autre, échantillonnée aux sommets des maillages."""
from pathlib import Path
src=Path('passage.py').read_text()
exec(src[:src.index("with open('passage'")])
with open('jeux'+lot+'.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['fil','voisin','jeu_mm','x','y','z'])
 vv={n:verts(n) for n in wires}
 for i,n in enumerate(wires):
  for m in wires[i+1:]:
   d,p=min(((trees[b].find_nearest(p)[3],p) for a,b in [(n,m),(m,n)] for p in vv[a]),key=lambda t:t[0])
   w.writerow([n,m,round(d,4),*[round(x,3) for x in p]])
# Dix diagonales distinctes à permutation de signe global près et direction du jeu minimal.
from itertools import product
dirs=[Vector(v).normalized() for v in product((-1,0,1),repeat=3) if sum(bool(i) for i in v)>1 and next(i for i in v if i)==1]
assert len(dirs)==10
with open('oblique'+lot+'.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['fil','voisin','jeu_mm','direction','sens','contact'])
 for row in csv.DictReader(open('jeux'+lot+'.csv'),delimiter=';'):
  n,m=row['fil'],row['voisin']
  if float(row['jeu_mm'])>.55:continue
  p=Vector(tuple(float(row[k]) for k in 'xyz'))
  q=trees[m if trees[n].find_nearest(p)[3]<.002 else n].find_nearest(p)[0]
  coeff={}
  for name in (n,m):
   a,c=map(centre,joints(wires.index(name))[:2])
   coeff[name]=[facteur(u,a,c) for u in vv[name]]
  for num,v in enumerate(dirs+[(q-p).normalized()]):
   for sign in (-1,1):
    def moved(name,k):return tree(name,[u+v*(.25*k*t) for u,t in zip(vv[name],coeff[name])])
    hit=moved(n,sign).overlap(moved(m,-sign))
    w.writerow([n,m,row['jeu_mm'],num,sign,int(bool(hit))])
