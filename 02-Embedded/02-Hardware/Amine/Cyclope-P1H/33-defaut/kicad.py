from pathlib import Path
import shutil
src=Path('../27-logique')
shutil.copytree(src/'KiCad','KiCad',dirs_exist_ok=True)
for f in ['schema.py','placement.py']:
 s=(src/f).read_text().replace("'../19-monocarte','.'","'../19-monocarte','../24-front','../27-logique','../32-preavis'").replace('h27/','h33/').replace('H27 NAND','H33 PG').replace('P1H-27','P1H-33')
 if f=='schema.py':
  s=s.replace('DEM ARM SAFE','DEM ARM CLR_MEM').replace("('U84','8')}","('U84','8'),('Q331','2')}").replace("'C85980','C1623'","'C85973','C1623'").replace("'C85980','4n7'","'C85973','10n'").replace("'C76965','330p'","'C1518207','3n3'")
  s=s.replace("out=Path(", """rc('R321','C25776','30k',55.88,208.28,'INT_N GND')
rc('R331','C423231','1M6',55.88,266.7,'MEM RC_PG')
rc('C331','C1525','100n',111.76,266.7,'RC_PG GND')
rc('R332','C25783','39k',167.64,266.7,'SAFE CLR_MEM')
place('Q331','C151480',pkg+'SOT-23',243.84,264.16,'RC_PG PG_KILL CLR_MEM','G S D','ixx')
assert expected['U82','13']=='CLR_MEM'
out=Path(""")
 else:s=s.replace('coords=dict(', 'coords=dict(Q331=(17,4),R331=(16,7),C331=(18.5,7),R332=(16,9),R321=(7.1,12),')
 Path(f).write_text(s)
