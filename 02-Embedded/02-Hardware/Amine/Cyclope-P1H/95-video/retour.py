"""Étude limite des fuites par les ports, les courants de broche ne sont pas un courant d'alimentation garanti."""
from pathlib import Path
lines=['* H95 off rail, 12 pins at maximum current, adverse direction. Reduced model valid only near zero.',
 '.options reltol=.0001']
for side,cap in [('a',1),('b',16)]:
 for r in (150,1000,4700,100000):
  n=side+str(r)
  lines += [f'I{n} 0 {n} 30u',f'R{n} {n} 0 {r}',f'C{n} {n} 0 {cap}u ic=0',f'.save V({n})',
            f'.meas tran p{n} FIND V({n}) AT=1m',f'.meas tran q{n} FIND V({n}) AT=10m']
lines+=['.tran 0 10.1m 0 10u uic','.end']
Path('retourH95.cir').write_text('\n'.join(lines)+'\n')
