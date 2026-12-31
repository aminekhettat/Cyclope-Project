from champ import *
from itertools import product
with open('marges.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('code gap ref largeur_um z_min z_max'.split())
 for r in csv.DictReader(open('fabricant.csv'),delimiter=';'):
  core=float(r['coeur_um']);prep=float(r['interieur_um'])
  for g,ref,width in product([100,125],[4,5],[90,110]):
   z=ligne(core,prep,DK[r['type_interieur']],ref,w=width,g=g+100-width,h=3)[0]
   w.writerow([r['code'],g,ref,width,round(z/math.sqrt(1.05),3),round(z/math.sqrt(.95),3)])
