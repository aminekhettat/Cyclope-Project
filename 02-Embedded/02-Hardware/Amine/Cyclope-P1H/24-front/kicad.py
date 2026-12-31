"""Rejouer les projections isolées du verrou, après simulations."""
import shutil,subprocess
from pathlib import Path
src=Path('../23-kill/pilote100')
for name in ['passif','actif','suivi']:
 p=Path(name)
 p.mkdir(exist_ok=True)
 shutil.copytree(src/'KiCad',p/'KiCad',dirs_exist_ok=True)
 for f in ('schema.py','placement.py'):
  s=(src/f).read_text().replace("('../../19-monocarte',)","('../../19-monocarte','..')")
  s=s.replace('h23/pilote100/',f'h24/{name}/').replace('H23 pilote100',f'H24 {name}').replace('P1H-23','P1H-24')
  if name=='passif':
   el="rc('C241','C85980','4n7',55.88,208.28,'PG_KILL STOP_N')"
   coords='C241=(11.9,8.0),'
   s=s.replace("('R11','2'),","('R11','2'),('C241','1'),")
  else:
   el="""place('Q241','C151480',pkg+'SOT-23',345.44,198.12,'RETARD PG_KILL STOP_N','G S D','ixx')
rc('R241','C25783','39k',325.12,223.52,'PG_KILL RETARD')
rc('C241','C85980','4n7',375.92,223.52,'RETARD GND')"""
   coords='C241=(11.9,8.0),R241=(11.9,9.6),Q241=(16.6,8.0),'
   s=s.replace("('R11','2'),","('R11','2'),('Q241','2'),('R241','1'),")
   s=s.replace("print('Broches vérifiées'", """assert [got['Q241',str(i)] for i in (1,2,3)]==['RETARD','PG_KILL','STOP_N']
print('Broches vérifiées'""")
  if name=='suivi':el=el.replace("'C85980','4n7'","'C1518207','3n3'").replace('RETARD GND','RETARD SYS')
  s=s.replace('text(213,150,',el+'\ntext(213,150,').replace('coords=dict(U81','coords=dict(U81').replace('coords=dict(R11','coords=dict('+coords+'R11')
  s=s.replace("text(20,253,","text(20,250,").replace("text(20,264,","text(20,262,")
  (p/f).write_text(s)
  with (p/'implantation.txt').open('a' if f=='placement.py' else 'w') as log:
   subprocess.run(['python3',f],cwd=p,check=True,stdout=log)
