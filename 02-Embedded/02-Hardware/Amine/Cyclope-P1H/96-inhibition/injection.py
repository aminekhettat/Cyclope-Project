"""Deux diodes d’entrée identiques avec chute fixe de 300 mV, agrégées par paire."""
from pathlib import Path
lines=['* H96 sensitivity, 2 rails held at 2.884 V, V33 starts at zero, no active load',
 'Vmax clamp 0 2.584']
for rs in (1000,4700,47000):
 for rb in (1000,100000):
  n=f'a{rs}b{rb}'
  lines.extend([f'Rs{n} clamp {n} {rs/2}',f'Rb{n} {n} 0 {rb}',f'C{n} {n} 0 16u ic=0',
    f'.save V({n})',f'.meas tran p{n} FIND V({n}) AT=1m',f'.meas tran q{n} FIND V({n}) AT=100m'])
lines+=['.options reltol=.0001','.tran 0 101m 0 25u uic','.end']
Path('injectionH96.cir').write_text('\n'.join(lines)+'\n')
