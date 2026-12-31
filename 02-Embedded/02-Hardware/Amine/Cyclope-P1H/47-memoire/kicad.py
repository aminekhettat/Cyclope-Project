"""Reprendre les mêmes broches de comparaison que H34. Aucune modification du témoin."""
from pathlib import Path
import shutil,subprocess
src=Path('../34-memoire')
for variant in ['nor','nand']:
 d=Path(variant)
 d.mkdir(exist_ok=True)
 shutil.copytree(src/'KiCad',d/'KiCad',dirs_exist_ok=True)
 nor=variant=='nor'
 pins='VU INH QN QN PG_KILL VU GND PG_KILL QN FAUTE FAUTE ARM_N CLR_MEM SYS GND' if nor else 'PG_KILL SYS NPG NPG QN VU GND QN VU PILOTE FAUTE_N NPG VU SYS GND'
 for f in ['schema.py','placement.py']:
  s=(src/f).read_text().replace('h34/',f'h47/{variant}/').replace('H34 PG','H47 '+variant.upper()).replace('P1H-34','P1H-47'+variant.upper())
  s=s.replace("'../","'../../").replace("'../../32-preavis')","'../../32-preavis','..')")
  if f=='schema.py':
   s=s.replace('PG_KILL PILOTE SN SN QN VU GND QN VU DEM BUF_PG INH SYS SYS GND',pins)
   s=s.replace("('Q331','2'),('U341','1')","('U471','5'),('U471','8')" if nor else "('U471','1')")
   s=s.replace("'C25757','160k',55.88,185.42,'MIL PG_KILL'",("'C25741','100k'" if nor else "'C25783','39k'")+",55.88,185.42,'PILOTE PG_KILL'").replace("=='MIL'","=='PILOTE'")
   s=s[:s.index("rc('R341'")]+("rc('R471','C11702','1k',55.88,261.62,'FAUTE_N STOP_N')\n" if not nor else '')+s[s.index("rc('C341'"):]
   s=s[:s.index("rc('R332'")]+s[s.index("assert expected['U82'"):]
   if nor:
    s=s.replace('ARM NC GND NC MEM','ARM ARM_N GND NC MEM')
    a=s.index("place('U341'")
    s=s[:a]+s[a:].replace('C4469587','C4471167').replace('1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC EP','1Y 1A 1B 2Y 2A 2B GND 3A 3B 3Y 4A 4B 4Y VCC EP').replace('iioiiovoiioiivv','oiioiiviioiiovv')
   else:
    s=s.replace('CLR_MEM','SAFE').replace('STOP_N reçoit les ordres à drain ouvert, y compris les défauts.','STOP_N reçoit FAUTE_N par R471 et les ordres à drain ouvert.')
    s+="\nassert {k for k,v in got.items() if v=='STOP_N'}=={('J0','4'),('R471','2'),('U81','3')}\n"
  else:
   s=s[:s.index('Q331=')]+('' if nor else 'R471=(16,7),')+s[s.index('C341='):]
   s=s.replace('R342=(10.9,9.6),R332=(16,9),','')
  (d/f).write_text(s.replace('U341','U471').replace('C341','C471'))
 with (d/'implantation.txt').open('w') as log:
  for f in ('schema.py','placement.py'):
   subprocess.run(['python3',f],cwd=d,stdout=log,check=True)
# Fermer aussi le port virtuel STOP sur Q281 de la variante Ac.
for variant in ['direct','serie']:
 d=Path(variant)
 d.mkdir(exist_ok=True)
 shutil.copytree(Path('nand/KiCad'),d/'KiCad',dirs_exist_ok=True)
 for f in ('schema.py','placement.py'):
  s=(Path('nand')/f).read_text().replace('h47/nand/',f'h47/{variant}/').replace('P1H-47NAND','P1H-47'+variant.upper())
  if f=='schema.py':
   s=s.replace("TOUCHE STOP_N EN","TOUCHE GPIO45 EN").replace('SW1 STOP_N EN','SW1 IO45 EN').replace('ppxd iipd','ppxo iipd').replace("('J0','4'),('R471','2')","('Q281','3'),('R471','2')")
   gate='GPIO45' if variant=='direct' else 'GRILLE'
   x=f"""place('Q281','C151480',pkg+'SOT-23',243.84,264.16,'{gate} GND STOP_N','G S D','ixd')
rc('R28','C25744','10k',167.64,266.7,'{gate} GND')
"""
   if variant=='serie':x+="rc('R472','C11702','1k',320.04,264.16,'GPIO45 GRILLE')\n"
   s=s.replace('out=Path(',x+'out=Path(')
  else:
   s=s.replace('coords=dict(', 'coords=dict(Q281=(17,4),R28=(16,9),'+('R472=(16,11),' if variant=='serie' else ''))
  (d/f).write_text(s)
 with (d/'implantation.txt').open('w') as log:
  for f in ('schema.py','placement.py'):
   subprocess.run(['python3',f],cwd=d,stdout=log,check=True)
