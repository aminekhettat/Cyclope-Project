"""Tester si le résultat reste valable en modifiant les épaisseurs de résine."""
from pathlib import Path
import math,csv,sys
sys.path.insert(0,'../61-empilage')
from champ import ligne
with open('hauteur.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('plan largeur facteur_Dk echelle_isolants pas Z_ohm ps_mm'.split())
 for ref,width,dk in [(4,90,.95),(5,110,1.05)]:
  for m in [.9,1,1.1]:
   for step in (3,1.5):
    z,t,c=ligne(100*m,202.8*m,4.4,ref,width,245-width,h=step)
    w.writerow([ref,width,dk,m,step,round(z/math.sqrt(dk),4),round(t*math.sqrt(dk),5)])
