"""Reprendre les deux variantes H23 avec les symboles et règles de H12."""
import shutil,subprocess
from pathlib import Path
src=Path('../12-verrou')
for name,source in (('memoire','MEM'),('pilote','PILOTE'),('pilote100','PILOTE')):
 assert Path(('kill' if name=='memoire' else name)+'H23.csv').exists()
 p=Path(name)
 p.mkdir(exist_ok=True)
 shutil.copytree(src/'KiCad',p/'KiCad',dirs_exist_ok=True)
 for f in ('schema.py','placement.py'):
  s=(src/f).read_text().replace("('../02-axp','../05-comparaison','../07-conversion','../08-verrou','.')","('../../19-monocarte',)").replace('../../Cyclope-P1G','../../../Cyclope-P1G')
  s=s.replace('h12/',f'h23/{name}/').replace('H12  ',f'H23 {name}  ').replace('P1H-12','P1H-23')
  s=s.replace("INT_N V33'","INT_N V33 PG_KILL'").replace("ppxd iip'","ppxd iipd'").replace("DEM INT_N MEM'","DEM INT_N PG_KILL'")
  s=s.replace('qui maintient KILL haut.',"qui autorise le convertisseur. PG bas demande l’arrêt.")
  s=s.replace("text(213,150,",f"rc('R11','C25744','10k',55.88,185.42,'{source} PG_KILL')\ntext(213,150,")
  if name=='pilote100':s=s.replace("'R11','C25744','10k'","'R11','C25741','100k'")
  s=s.replace('coords=dict(U81','coords=dict(R11=(8.6,9.6),U81')
  s=s.replace("print('Broches vérifiées'", """assert {k for k,v in got.items() if v=='PG_KILL'}=={('J0','8'),('R11','2'),('U84','8')}
assert got['R11','1']=='"""+source+"""'
print('Broches vérifiées'""")
  (p/f).write_text(s)
  with (p/'implantation.txt').open('a' if f=='placement.py' else 'w') as log:
   subprocess.run(['python3',f],cwd=p,check=True,stdout=log)
