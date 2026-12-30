"""Relecture du calcul à découpage après le lancement de decoupage.sh."""
from pathlib import Path
from courbes import lecture
import csv, subprocess, sys
p=Path(Path('calculs/dossier-ti.txt').read_text().splitlines()[0])
if not p.exists(): p=Path('calculs')/p.name
log=p/'Decoupage.log'
raw=p/'Decoupage.raw'
subprocess.run([sys.executable,'extraire.py',log],check=True)
subprocess.run([sys.executable,'verifier.py',raw],check=True)
r=next(csv.DictReader(open('rapports/Decoupage.csv'),delimiter=';'))
h=raw.open('rb').read(4096).split('Binary:\n'.encode('utf-16le'))[0].decode('utf16')
names=[s.split()[1].lower() for s in h.split('Variables:')[-1].splitlines() if s.strip()]
il=names.index('i(l1)')
v=names.index('v(out)')
peak=dem=0
for row in lecture(raw):
 peak=max(peak,abs(row[il]))
 if abs(row[0])<.0014:dem=max(dem,row[v])
assert abs(dem-float(r['dem']))<.005
a={k:float(x) for k,x in r.items()}
with open('rapports/Decoupage.md','w') as f:
 print(f"""# Contrôle du convertisseur à découpage

Le calcul LTspice de 2,4 ms a atteint sa fin. Les extrema de tension ont été relus sur la courbe binaire avec une tolérance de 5 mV. Le modèle TI avertit sur les coefficients d’émission de certaines diodes internes.

Batterie de 3,2 V à vide. Pont de 511 et 91 kΩ, inductance de 470 nH avec 26 mΩ, boucle de 110,52 mΩ et 300 nH, interrupteur déjà passant de 75 mΩ. Capacités utiles de 22, 10 et 33 µF. Les charges agrégées valent 195, 505, 400 puis 910 mA. Ce banc simplifie les LDO et la limitation du port.

- Maximum avant 1,4 ms de {dem:.4f} V, phase incluant le premier palier.
- Entre 1,4 et 2,4 ms, sortie de {a['creux']:.4f} à {a['haut']:.4f} V.
- Minimum de VSYS de {a['vsysmin']:.4f} V sous charge et minimum de VIN en stress de {a['entree']:.4f} V.
- Courant cellule moyen de {a['cellule']:.4f} A entre 1,93 et 1,99 ms.
- Courant de bobine absolu maximal de {peak:.3f} A. Une marge de 20 % demanderait {peak*1.2:.3f} A, à comparer à 5,5 A annoncés pour la saturation. Contrôler séparément le courant efficace et l’échauffement.

La plage de 3 à 3,6 V en charge est {'respectée' if a['creux']>=3 and a['haut']<=3.6 else 'franchie'} dans ce seul essai. La vérification du démarrage, des domaines de protection et de la cellule sur carte reste indispensable.""",file=f)
