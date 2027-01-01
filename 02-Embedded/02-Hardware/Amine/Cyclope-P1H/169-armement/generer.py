"""Trois coupures successives sur charges fictives, alimentation haute à 2,8 V."""
from pathlib import Path
src=Path('../164-diodes/R164.cir').read_text()
cases=[('io','ji,ret',2.705,21,22),('av','ja,ga',2.605,22,23),('dv','jd,ret',1.430,23,26)]
for name,step in [('Armement','1u'),('Fin','.25u')]:
 lines=['H169 camera H165 pertes courtes sous charge fictive']
 for l in src.splitlines()[1:]:
  if l.startswith(('.end','.meas','*')):continue
  if l.startswith('.param k='):l='.param k=1.1965 reg=2.8 flex=.094144'
  if l.startswith(('R35 ','R36 ')):l=l.replace('10k','24.9k')
  if l.startswith('Vi '):l='Vi gatei 0 PWL(0 0 3m 0 5m 1 21.121m 1 21.122m 0 21.141m 0 21.142m 1)'
  if l.startswith('Va '):l='Va gatea 0 PWL(0 0 9m 0 11m 1 22.121m 1 22.122m 0 22.181m 0 22.182m 1)'
  if l.startswith('Ven '):l='Ven en gb PWL(0 0 15m 0 15.001m 3.094 23.121m 3.094 23.122m 0 23.241m 0 23.242m 3.094)'
  if l.startswith('Vtest '):l='Vtest test 0 PWL(0 0 20.5m 0 20.505m 1)'
  if l.startswith('.tran '):l=f'.tran 0 26m 0 {step}'
  lines.append(l)
 for label,node,floor,start,end in cases:
  lines.extend([f'.meas tran {label}_avant FIND V({node}) AT={start}m',
   f'.meas tran {label}_bas MIN V({node}) FROM {start}m TO {end}m',
   f'.meas tran {label}_chute WHEN V({node})={floor} FALL=1 TD={start}m',
   f'.meas tran {label}_retour WHEN V({node})={floor} RISE=1 TD={start}m',
   f'.meas tran {label}_apres FIND V({node}) AT={end}m'])
 for p in ['adc_io','adc_a']:
  for op in ['MIN','MAX']:lines.append(f'.meas tran {p}_{op} {op} V({p},gr) FROM 21m TO 26m')
 Path(name+'.cir').write_text('\n'.join(lines+['.end','']))
