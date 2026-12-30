from pathlib import Path
import csv,subprocess,sys
from courbes import lecture
d=Path('calculs/commutation/Detail')
assert 'Total elapsed time:' in d.with_suffix('.log').read_text(errors='replace')
subprocess.run([sys.executable,'extraire.py',d.with_suffix('.log')],check=True)
subprocess.run([sys.executable,'verifier.py',d.with_suffix('.raw')],check=True)
r=next(csv.DictReader(open('rapports/Detail.csv'),delimiter=';'))
m=list(csv.DictReader(open('rapports/Matrice.csv'),delimiter=';'))[42]
il=0
for row in lecture(d.with_suffix('.raw')):il=max(il,abs(row[6]))
with open('rapports/Commutation.md','w') as f:
 print('# Contrôle à découpage du TPS63802\n',file=f)
 print('Batterie de 3,2 V, AWG 26 sur 30 cm, charge agrégée, sans TPS2553. Comparaison avec le cas 43 du modèle moyen. Dans ce dernier, BAT comporte aussi 1 µF. Le modèle TI utilise un pont 280 et 50 kΩ et une bobine linéaire de 470 nH.\n',file=f)
 for k,label in [('creux','Minimum en charge en V'),('haut','Maximum en charge en V'),('entree','Minimum de VIN en stress en V'),('cellule','Courant cellule moyen en stress en A')]:
  a,b=float(r[k]),float(m[k])
  print(f'- {label}. TI {a:.4f}, modèle moyen {b:.4f}, différence signée {a-b:+.4f}.',file=f)
 print(f"\nMaximum de sortie jusqu’à 1,4 ms de {float(r['dem']):.4f} V. Minimum de VSYS sous charge de {float(r['vsysmin']):.4f} V. Courant absolu maximal de bobine de {il:.3f} A, soit {1.2*il:.3f} A avec 20 % de marge.\n",file=f)
 print('Les écarts ne peuvent pas être extrapolés aux autres paramètres. La fréquence, le rendement et les protections du circuit réel demandent un contrôle sur carte. Le solveur avertit que des diodes du modèle TI ont un coefficient d’émission très faible.',file=f)
