"""Comparer la version à régulateur interne sous réserve d’accord du fabricant."""
from pathlib import Path
src=Path('sequence.cir').read_text()
s=src.replace('x 3','x 2').replace('.step param vio list 1.8 2.8','.param vio=1.8').replace('5.2u','4.2u').replace('if(vio>2,.006,.004)','.070').replace('+max(0,I(Vd))','')
s='\n'.join(l for l in s.splitlines() if not l.startswith(('Vco ','Bdig ','Vd ','Sd ','Cd ','Bd ','.meas tran dvdd ','.meas tran debut_d ','.meas tran fin_d ')))+'\n'
Path('interne.cir').write_text(s)
