"""Rebâtir le témoin B depuis H11, sans toucher à la référence."""
import shutil,subprocess
from pathlib import Path
src=Path('../11-puissance')
dest=Path('BQ')
shutil.copytree(src/'KiCad',dest/'KiCad',dirs_exist_ok=True)
for f in ['schema.py','placement.py']:
 s=(src/f).read_text().replace("('../02-axp','../05-comparaison','.')","('../../02-axp','../../05-comparaison','../../11-puissance')").replace('../../Cyclope-P1G','../../../Cyclope-P1G').replace('h11/','h35/').replace('H11','H35').replace('P1H-11','P1H-35')
 s=s.replace("rc('R93','C29402','30k1',353.06,96.52,'TS GND')","text(315,99,'R93 omise • essai H35')").replace("'C25907','5k23'","'C25744','10k'").replace('103AT','MF55 103F3950').replace('limites thermiques H09','limites thermiques H35')
 s=s.replace('R93=(6,13.9),','').replace('==27','==25')
 (dest/f).write_text(s)
 subprocess.run(['python3',f],cwd=dest,check=True)
