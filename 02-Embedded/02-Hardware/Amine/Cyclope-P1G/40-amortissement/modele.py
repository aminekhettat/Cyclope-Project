"""Lignes avant et après boîtier 0402. Longueur verticale majorée à 1 mm."""
import csv
from pathlib import Path
nets={x['net']:x for x in csv.DictReader(open('reseaux.csv'),delimiter=';')}
def length(n):
 a=nets[n];assert int(a['ouvert'])==0
 return float(a['cuivre_mm'])+int(a['vias'])
def lut(prefix):return 'table(rev,'+','.join(f'{i},{length(prefix+n)}' for i,n in enumerate(['PCLK','HREF','VSYNC']))+')'
s=Path('../39-commandes/fronts39.cir').read_text()
s='P1G F3 Serie 0402 sur U302\n.step param rev 0 2 1\n.step param rs list .001 21.78 22.22 33\n.step param edge'+s.split('.step param edge')[1]
s=s[:s.index('.param mm')]+'.param a_mm={'+lut('SRC_')+'} b_mm={'+lut('')+'}\nV1 '+s.split('\nV1 ')[1]
s=s.replace('T1 b 0 c 0 Z0={impedance} Td={mm*6p}', '''T1 b 0 x 0 Z0={impedance} Td={a_mm*6p}
Rserie x y {rs}
T2 y 0 c 0 Z0={impedance} Td={b_mm*6p}
.meas tran tx_max MAX V(b)
.meas tran tx_min MIN V(b) FROM 11n TO 18n''')
Path('fronts40.cir').write_text(s)
s=Path('../39-commandes/donnees39.cir').read_text()
# Géométrie des données et CPCLK identique, la variation de PCLK est incluse via bits.csv.
exec(Path('../38-dvp/modele.py').read_text().replace('donnees38.cir','donnees40.cir'))
s=Path('donnees40.cir').read_text().replace('Rclk cl clk 40','Rclk cl clk 62')
s=s.replace('Vclk cl',f'.param amont={length("SRC_PCLK")}\nVclk cl').replace('+routeclk}', '+routeclk+amont*6p}')
Path('donnees40.cir').write_text(s)
import math
l=0
for row in Path('Serie.txt').read_text().splitlines():
 t,n,*v=row.split()
 if t=='T' and n=='AVDD':
  layer,x,y,u,z,w=map(int,v)
  if min(x,u)>=331 and max(y,z)>281:continue
  assert w==180
  l+=math.hypot(u-x,z-y)*.05
s=Path('../35-distribution/analogique35.cir').read_text()
s=s.replace('1,43.992400','1,'+str(round(l*.01724/(.18*.035),6))).replace('2*.01724/(pi*.20*18)','if(rev,4*.01724/(pi*.15*18),2*.01724/(pi*.20*18))')
Path('analogique40.cir').write_text(s)
print('AVDD mm',l)
