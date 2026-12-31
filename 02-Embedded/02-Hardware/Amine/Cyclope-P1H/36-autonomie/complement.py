"""Conserver la série en cours. Tester une autre intégration sans modifier les paramètres électriques."""
from pathlib import Path
for n in (5,6,7,8):
 src=Path(f'chemin{n}H36.cir').read_text()
 assert src.count('method=trap')==1
 Path(f'gear{n}H36.cir').write_text(src.replace('method=trap','method=gear'))
