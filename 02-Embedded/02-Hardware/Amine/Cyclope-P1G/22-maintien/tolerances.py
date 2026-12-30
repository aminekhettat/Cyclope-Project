from itertools import product
import csv,math
from pathlib import Path
with open('marges.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['decalage_portee','colle','pcb','gonflement_par_face','tolerance_hauteur','marge_cellule','marge_paroi'])
 for d,a,t,g,h in product([-.1,0,.1],[.1,.15,.2],[.72,.8,.88],[0,.25,.5,.75],[0,.1,.2]):
  # Y de portée 6.10, composant externe 1,45, paroi à 7,80
  m=6.1+d-a-t-4.55-g
  n=7.8-(6.1+d-a+1.45+h)
  w.writerow([d,a,t,g,h,round(m,3),round(n,3)])
rows=list(csv.DictReader(open('marges.csv'),delimiter=';'))
for g in ['0','0.25','0.5','0.75']:
 r=[x for x in rows if x['gonflement_par_face']==g]
 print(g,min(float(x['marge_cellule']) for x in r),min(float(x['marge_paroi']) for x in r),sum(float(x['marge_cellule'])<=0 for x in r))
# Deuxième passe avec contrôle d'épaisseur des composants déjà assemblés
with open('selection.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['decalage_portee','colle','pcb','gonflement_par_face','hauteur_composant','marge_cellule','marge_paroi'])
 for d,a,t,g,h in product([-.05,0,.05],[.12,.15,.18],[.72,.8,.88],[0,.25,.5,.75],[1.45,1.5,1.55]):
  m=6.1+d-a-t-4.55-g
  n=7.8-(6.1+d-a+h)
  w.writerow([d,a,t,g,h,round(m,3),round(n,3)])
