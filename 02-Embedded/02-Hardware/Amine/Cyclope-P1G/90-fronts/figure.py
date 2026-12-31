"""Restituer les minima des 108 simulations. Aucune interpolation."""
from pathlib import Path
import csv
rows=list(csv.DictReader(open('pente.csv'),delimiter=';'))
assert len(rows)==108
g=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="615" viewBox="0 0 1000 615" role="img" aria-labelledby="titre info">','<title id="titre">Maintien de EN sous fuite USB de 1 kΩ</title><desc id="info">En fonctionnement, sur les fronts de 20 à 100 microsecondes, les deux modèles dépassent 1,2 volt dans tous les cas de câblage simulés.</desc>','<rect width="100%" height="100%" fill="#f3f6f9"/>','<g font-family="DejaVu Sans, sans-serif" fill="#143047">']
def txt(x,y,s,size=16,centre=False,bold=False,col='#143047'):
 g.append(f'<text x="{x}" y="{y}" text-anchor="{"middle" if centre else "start"}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{col}">{s}</text>')
txt(32,38,'CYCLOPE   /   GEN3     •     LOT 90     /     ESSAI DE MAINTIEN',14,bold=True,col='#406074')
txt(32,81,'La caméra peut-elle rester allumée à l’insertion USB ?',28,bold=True)
txt(32,113,'Tension minimale de EN en volts, avec une commande haute et une fuite de 1 kΩ vers USB5.',17)
txt(32,157,'SYS',15,bold=True)
txt(32,180,'Durée',14)
for c in [0,1]:
 x=136+425*c
 txt(x+198,155,'Seuil simulé de Q2 à '+['0,45 V','1,00 V'][c],17,True,True)
 for j,res in enumerate([.03,.3,2]):
  xx=x+j*133
  txt(xx+64,184,f'{res:g} Ω'.replace('.',','),15,True)
  for i,t in enumerate([1,5,10,20,50,100]):
   y=198+47*i
   if not j and not c:txt(32,y+26,f'{t} µs',17,bold=True)
   a=[float(r['mini']) for r in rows if int(r['coin'])==c and float(r['massefil'])==res and round(float(r['montee'])*1e6)==t]
   assert len(a)==3
   v=min(a);color='#006858' if v>=1.2 else '#8b4521' if v>.4 else '#862e42'
   g.append(f'<rect x="{xx}" y="{y}" width="128" height="41" rx="4" fill="{color}"/>')
   txt(xx+64,y+27,f'{v:.3f}'.replace('.',','),18,True,True,'white')
for x,s,color in [(32,'Bas ≤ 0,40 V','#862e42'),(283,'Indéterminé entre les seuils','#8b4521'),(692,'Haut ≥ 1,20 V','#006858')]:
 g.append(f'<rect x="{x}" y="507" width="16" height="16" rx="2" fill="{color}"/>')
 txt(x+23,521,s,15)
txt(32,562,'Les colonnes indiquent la résistance du retour de masse. Chaque case retient le pire de trois câblages.',15)
txt(32,589,'Source : pente90.cir, 108 cas LTspice. Le modèle ne simule pas la sortie V33 ni le flux vidéo.'.replace('Source : ','Données de '),15,col='#406074')
Path('maintien.svg').write_text('\n'.join(g+['</g></svg>']))
