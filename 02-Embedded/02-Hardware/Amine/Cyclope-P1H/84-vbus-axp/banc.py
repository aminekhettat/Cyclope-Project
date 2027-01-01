"""Chemins passifs à demande imposée. Le dispositif de coupure est fermé."""
from itertools import product
from pathlib import Path
import csv
rows=[]
lines=['* AXP2101 compliance: imposed input load after ramp. No active current limit.']
points=[(0,0),(1,30),(2,100),(3,320),(4,440),(5,500),(6,900),(7,1500),(8,30)]
for i,(v,r,h) in enumerate(product([4.75,5.25],[.15,.55],[0,.135])):
 rows.append([i,v,r,h])
 lines.extend([f'V{i} src{i} 0 {v}',f'Rw{i} src{i} port{i} {r}',f'Iaux{i} port{i} 0 1.5m',f'Rpass{i} port{i} ax{i} {.045+h}',f'C{i} ax{i} 0 10u'])
 pwl=' '.join(f'{t}m {a}m {t+.999}m {a}m' for t,a in points)
 lines.append(f'I{i} ax{i} 0 PWL({pwl})')
 for t,a in points[1:]:
  lines.append(f'.meas tran p{i}t{t} FIND V(ax{i}) AT={t+.9}m')
lines.extend(['.tran 0 9m 0 5u','.end'])
Path('margeH84.cir').write_text('\n'.join(lines)+'\n')
with open('chemins.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Source_V Câble_ohm Ajout_ohm'.split());w.writerows(rows)
