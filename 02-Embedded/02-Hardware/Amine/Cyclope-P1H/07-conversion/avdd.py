"""Rejeu de l’enveloppe SYS avec deux hypothèses de sortie ALDO."""
import csv
from pathlib import Path
with open('formes.csv') as f:raw=list(csv.DictReader(f,delimiter=';'))
lines=['* Replay TPS63802 input across hypothetical ALDO2','* Times shifted by -550us, worst bin value held',' .step param dropout list .05 .15 .2 .25',' .step param cap list 1u 2.2u 4.7u',' .step param corner list 0 1 2 3','.param sink=floor(corner/2) ref=if(corner-2*sink>.5,2.8,2.716)']
for j in range(4):
 vals=[float(x['V(vin)_min' if j<3 else 'V(esp)_min']) for x in raw if int(x['test'])==j%3 and int(x['debut_us'])>=550]
 assert len(vals)==210
 lines.append(f'Vsys{j} sys{j} 0 PWL(')
 for i,v in enumerate(vals):
  lines.append(f'+ {i}u {v} {i+.99}u {v}')
 lines.append('+ )')
 lines.extend([f'Breg{j} src{j} 0 V=min(ref,V(sys{j})-dropout)',
 f'Bpass{j} 0 av{j} I=limit((V(src{j})-V(av{j}))/.25,-sink*.30,.30)',
 f'Cana{j} av{j} 0 {{cap}} Rser=10m',
 f'Iana{j} av{j} 0 28m',
 f'Bfail{j} fail{j} 0 V=if(V(av{j})<2.6,1,0)',
 f'.meas tran low{j} min V(av{j})',
 f'.meas tran time{j} integ V(fail{j})'])
lines.extend(['.tran 0 210u 0 50n','.end'])
Path('avddH07.cir').write_text('\n'.join(x.strip() for x in lines)+'\n')
