"""Étude paramétrique de gravure à entraxe inchangé. Limites non contractuelles."""
from champ import *
from itertools import product
with open('dispersion.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('g_nom ref largeur_um gap_um facteur_Dk pas_um Z_ohm'.split())
 for g,ref,width,mult in product([100,125],[4,5],[90,100,110],[.95,1,1.05]):
  # Une multiplication homogène des permittivités divise Z par la racine du facteur.
  z=ligne(130,108.8,4.16,ref,w=width,g=g+100-width,h=3)[0]/math.sqrt(mult)
  w.writerow([g,ref,width,g+100-width,mult,3,round(z,3)])
 for ref in (4,5):
  for h in (5,2.5,1.25):
   z=ligne(130,108.8,4.16,ref,g=125,h=h)[0]
   w.writerow([125,ref,100,125,1,h,round(z,3)])
  assert abs(z-ligne(130,108.8,4.16,ref,g=125,h=2.5)[0])<.3
