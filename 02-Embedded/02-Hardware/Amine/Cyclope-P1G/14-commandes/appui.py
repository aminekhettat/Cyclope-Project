"""Majorant de flexion sur appui centré et deux longerons encastrés. Pas de calcul de fatigue."""
from itertools import product
import csv
with open('appui.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('N module_MPa largeur_mm epaisseur_mm jeu_cellule_mm fleche_appui_mm contrainte_MPa fleche_carte_mm marge_cellule_mm course_membrane_mm'.split())
 for p,e,b,t,j in product([3,5,10],[1200,2200],[4,8],[.9,1,1.2,1.3,1.4,1.5],[.4,.9,.6,1.1]):
  # Réaction p/2 sur chaque rive à portée 5,2 mm. Carte simplement appuyée sur 5,2 mm.
  l=5.2
  y=p/2*l**3/(3*e*b*t**3/12)
  sigma=3*p*l/(b*t*t)
  pcb=p*l**3/(48*18000*b/12)
  w.writerow([p,e,b,t,j,*[round(x,4) for x in [y,sigma,pcb,j-y-pcb,.16+.25+y+pcb]]])
