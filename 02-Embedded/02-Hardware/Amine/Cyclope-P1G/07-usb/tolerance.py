"""Tester les décalages latéraux et longitudinaux sur l’enveloppe balayée en translation."""
from itertools import product
from pathlib import Path
exec(Path('insertion.py').read_text())
with open('tolerance.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['largeur','epaisseur','retrait','dx','dy','dz','obstacles'])
 for (largeur,ep),recul,dx,dy,dz in product([(12,6),(12.8,6.6),(14,7)],[.05,.4,.7,1.],[-.15,0,.15],[-.15,0,.15],[-.2,0,.2]):
  plug.dimensions=(largeur,ep,16)
  plug.location=(45+dx,4.1+dy,-11.45-recul-8+dz)
  b.context.view_layer.update()
  model=arbre(plug)
  w.writerow([largeur,ep,recul,dx,dy,dz,', '.join(i for i,t in obs.items() if t.overlap(model)) or 'aucune'])
