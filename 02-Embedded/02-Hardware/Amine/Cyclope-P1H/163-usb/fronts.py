"""Sensibilité de la dérivation D+ à longueur et capacité imposées."""
import csv,math
from pathlib import Path
lines=['H163 comparaison normalisee D+ depuis la resistance serie vers jonction idealisee',
'.options plotwinsize=0 numdgt=9 reltol=0.0001',
'.tran 0 15n 0 2p','Vstep s 0 pulse(0 1 1n 2n 2n 30n 60n)']
with open('Axes.csv') as f:axes=list(csv.DictReader(f,delimiter=';'))
rows=[]
for rev in ['161','163']:
 paths=[r for r in axes if r['Revision']==rev and r['Net']=='USB_DP']
 stub=sum(float(r['Long_mm']) for r in paths if min(float(r['x1']),float(r['x2']))>=112.9 and max(float(r['y1']),float(r['y2']))<=72.95)
 assert (13<stub<15 if rev=='161' else 5<stub<6)
 main=sum(float(r['Long_mm']) for r in paths)-stub
 rows.append([rev,main,stub])
 for cap in [1,5,10]:
  tag=rev+str(cap)
  lines.extend([f'Rs{tag} s a{tag} 35',f'Tm{tag} a{tag} 0 j{tag} 0 Z0=50 TD={(main-(0.75+0.7+0.4+0.7+1.1*math.sqrt(2)))*6.5}p',
   f'Tb{tag} j{tag} 0 d{tag} 0 Z0=50 TD={stub*6.5}p',f'Cd{tag} d{tag} 0 {cap}p',
   f'Rout{tag} j{tag} 0 45',f'.meas tran t{tag} WHEN V(j{tag})=0.28125 RISE=1',
   f'.meas tran m{tag} MAX V(j{tag}) FROM 1n TO 15n',f'.meas tran v{tag} FIND V(j{tag}) AT 14n'])
assert abs(rows[0][1]-rows[1][1])<1e-6
with open('Derivation.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Rev','Hors_branche_mm','Branche_D1_mm']);w.writerows(rows)
Path('Fronts.cir').write_text('\n'.join(lines+['.end','']))
