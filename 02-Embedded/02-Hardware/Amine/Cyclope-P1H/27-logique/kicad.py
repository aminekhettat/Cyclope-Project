"""Projection de U83 en BQA, dessin TI 4224636/A également utilisé par U82."""
import shutil,subprocess
from pathlib import Path
src=Path('../23-kill/pilote100')
shutil.copytree(src/'KiCad','KiCad',dirs_exist_ok=True)
fp=Path('KiCad/Cyclope.pretty/BQA0014A.kicad_mod')
fp.write_text(fp.read_text().replace('SN74HCS74 BQA','SN74HCS74 et SN74HCS00-Q1 BQA'))
for f in ('schema.py','placement.py'):
 s=(src/f).read_text().replace("('../../19-monocarte',)","('../19-monocarte','.')").replace('../../../Cyclope-P1G','../../Cyclope-P1G')
 s=s.replace('h23/pilote100/','h27/').replace('H23 pilote100','H27 NAND').replace('P1H-23','P1H-27')
 if f=='schema.py':
  s=s[:s.index("place('U83'")]+"""place('U83','C4469587','Cyclope:BQA0014A',355.6,55.88,'TOUCHE SYS APPUI APPUI ARM PB GND INH DEM MEM PILOTE INH SYS SYS GND','1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC EP','iioiiovoiioiivv')
"""+s[s.index('text(117,89,'):]
  s=s.replace("'R85','C25792','47k',355.6,96.52","'R85','C32298','137k',355.6,109.22").replace("'R89','C25796','56k',355.6,116.84","'R89','C25757','160k',355.6,129.54")
  s=s.replace("rc('R86','C25783','39k',55.88,147.32,'SYS PB')","text(20,147,'PB actif bas, sans R86.')").replace("'R11','C25741','100k'","'R11','C423231','1M6'")
  s=s.replace("ARM autorise U83A","ARM autorise la touche").replace('4    Autorisation EN','4    Logique PB et EN')
  s=s.replace("print('Broches vérifiées'", """assert [got['U83',str(i)] for i in range(1,16)]=='TOUCHE SYS APPUI APPUI ARM PB GND INH DEM MEM PILOTE INH SYS SYS GND'.split()
print('Broches vérifiées'""")
 else:
  s=s.replace('U83=(12,2.4)','U83=(11.4,3.8)').replace('R86=(5.86,6.45),','').replace('C86=(12,4.22)','C86=(11.55,1.14)').replace('R89=(12.2,5.35)','R89=(12.2,7.7)')
  s=s.replace('  board.Add(fp)',"""  if ref=='U83':
   assert len([p for p in fp.Pads() if p.GetNumber()])==15
   for i,net in enumerate('TOUCHE SYS APPUI APPUI ARM PB GND INH DEM MEM PILOTE INH SYS SYS GND'.split(),1):
    assert fp.FindPadByNumber(str(i)).GetNetname().endswith('/'+net)
  board.Add(fp)""")
  s+="""\nstrictlog=Path('drc-020.rpt').read_text()
assert '** Found 0 DRC violations **' in strictlog and '** Found 0 Footprint errors **' in strictlog
assert strictlog.count('[unconnected_items]')==log.count('[unconnected_items]')
shutil.rmtree(folder.parent)
"""
 Path(f).write_text(s)
 with Path('implantation.txt').open('a' if f=='placement.py' else 'w') as log:
  subprocess.run(['python3',f],check=True,stdout=log)
