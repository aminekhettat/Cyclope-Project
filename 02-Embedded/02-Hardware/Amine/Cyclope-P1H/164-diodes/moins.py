"""Branche D2 vue de la jonction côté A7. Impédances de sensibilité."""
import csv,math
from pathlib import Path
lines=['H164 D- sensibilite branche D2, J1 ramene a la jonction',
'.options plotwinsize=0 numdgt=9 reltol=0.0001',
'.tran 0 15n 0 2p','Vstep s 0 pulse(0 1 1n 2n 2n 30n 60n)']
with open('Axes.csv') as f:axes=list(csv.DictReader(f,delimiter=';'))
rows=[]
for rev,z in [(161,50),(164,50),(164,40),(164,30)]:
 paths=[r for r in axes if r['Revision']==str(rev) and r['Net']=='USB_DM']
 stub=(1.05*math.sqrt(2)+(.235 if rev==164 else 0))
 main=sum(float(r['Long_mm']) for r in paths)-stub-.95-.6-.45*math.sqrt(2)
 rows.append([rev,z,main,stub])
 for cap in [1,5,10]:
  tag=f'{rev}{z}{cap}'
  lines.extend([f'Rs{tag} s a{tag} 35',f'Tm{tag} a{tag} 0 j{tag} 0 Z0=50 TD={main*6.5}p',
   f'Tb{tag} j{tag} 0 d{tag} 0 Z0={z} TD={stub*6.5}p',f'Cd{tag} d{tag} 0 {cap}p',
   f'Rout{tag} j{tag} 0 45',f'.meas tran t{tag} WHEN V(j{tag})=0.28125 RISE=1',
   f'.meas tran m{tag} MAX V(j{tag}) FROM 1n TO 15n',f'.meas tran v{tag} FIND V(j{tag}) AT 14n'])
assert abs(rows[0][2]-rows[1][2])<1e-6
with open('Jonction.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Rev','Z_ohm','Tronc_mm','Branche_D2_mm']);w.writerows(rows)
Path('Moins.cir').write_text('\n'.join(lines+['.end','']))
