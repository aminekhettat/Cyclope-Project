from pathlib import Path
import shutil
src=Path('../33-defaut')
shutil.copytree(src/'KiCad','KiCad',dirs_exist_ok=True)
pins='PG_KILL PILOTE SN SN QN VU GND QN VU DEM BUF_PG INH SYS SYS GND'
for f in ['schema.py','placement.py']:
 s=(src/f).read_text().replace('h33/','h34/').replace('H33 PG','H34 PG').replace('P1H-33','P1H-34')
 if f=='schema.py':
  s=s.replace("rc('R11','C423231','1M6',55.88,185.42,'PILOTE PG_KILL')","rc('R11','C25757','160k',55.88,185.42,'MIL PG_KILL')").replace("('Q331','2')}","('Q331','2'),('U341','1')}").replace("['R11','1']=='PILOTE'","['R11','1']=='MIL'")
  s=s[:s.index("text(20,253")]+s[s.index("rc('R321'"):]
  s=s[:s.index("rc('R331'")]+f"""rc('R341','C25757','160k',55.88,261.62,'VU RC_PG')
rc('R342','C25757','160k',55.88,165.1,'BUF_PG MIL')
rc('C341','C1525','100n',111.76,261.62,'SYS GND')
place('U341','C4469587','Cyclope:BQA0014A',350.52,200.66,'{pins}','1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC EP','iioiiovoiioiivv')
"""+s[s.index("rc('R332'"):]
  s+=f"\nassert [got['U341',str(i)] for i in range(1,16)]=='{pins}'.split()\n"
 else:s=s.replace('R331=(16,7),C331=(18.5,7)','R341=(16,7),C341=(21.5,1.14),U341=(21.5,3.8),R342=(10.9,9.6)')
 Path(f).write_text(s)
