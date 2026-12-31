"""Tester le MAX16150A avec l'armement H23, sans modifier la référence."""
import shutil,subprocess
from pathlib import Path
src=Path('../23-kill/pilote100')
shutil.copytree(src/'KiCad','KiCad',dirs_exist_ok=True)
for f in ('schema.py','placement.py'):
 s=(src/f).read_text().replace("('../../19-monocarte',)","('../19-monocarte','.')").replace('../../../Cyclope-P1G','../../Cyclope-P1G')
 s=s.replace('h23/pilote100/','h26/').replace('H23 pilote100','H26 MAX16150A').replace('P1H-23','P1H-26').replace('PG_KILL','PG_CLR')
 if f=='schema.py':
  s=s[:s.index("place('U84'")]+"""place('U84','C3688042',pkg+'SOT-23-6',152.4,144.78,'PB GND SYS DEM INT_N PG_CLR','PB_IN GND VCC OUT INT_N CLR_N','ivvodi',val='MAX16150A')
text(117,180,'Appui court 50 ms et forcé 8 s, valeurs nominales.')
"""+s[s.index("rc('R87'"):]
  s=s.replace("('U84','8')","('U84','6')")
  s=s.replace("print('Broches vérifiées'", """assert [got['U84',str(i)] for i in range(1,7)]=='PB GND SYS DEM INT_N PG_CLR'.split()
print('Broches vérifiées'""")
 else:
  s=s.replace('U84=(3.3,7)','U84=(2.65,7.8)').replace('C82=(2.4,9.12),C83=(4.1,10.48),','')
  s=s[:s.index("   if ref=='U84'")]+s[s.index('  board.Add(fp)'):]
  s=s.replace('  board.Add(fp)',"""  if ref=='U84':
   assert len(list(fp.Pads()))==6
   for i,net in enumerate('PB GND SYS DEM INT_N PG_CLR'.split(),1):
    assert fp.FindPadByNumber(str(i)).GetNetname().endswith('/'+net)
  board.Add(fp)""")
 Path(f).write_text(s)
 with Path('implantation.txt').open('a' if f=='placement.py' else 'w') as log:
  subprocess.run(['python3',f],check=True,stdout=log)
