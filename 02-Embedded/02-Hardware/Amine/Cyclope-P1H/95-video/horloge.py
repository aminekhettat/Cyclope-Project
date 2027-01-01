"""Descente de XCLK après inhibition en plein niveau haut. Comparer à la sortie active H60."""
from pathlib import Path
lines=['* H95 disable from high, 22 ohm series, 5 uA adverse leakage, no line inductance',
 'Vcam cam 0 2.8','Vkill kill 0 PWL(0 1 5n 1 5.1n 0)',
 '.model isol SW(Ron=50 Roff=1e12 Vt=.5 Vh=0)']
for r in (0,1000,4700,10000,100000000):
 for c in (8,15,30):
  n=f'r{r}c{c}'
  if r:
   lines += [f'S{n} cam s{n} kill 0 isol',f'R{n} s{n} 0 {r}']
  else:
   lines += [f'B{n} drv{n} 0 V=2.8*V(kill)',f'R{n} drv{n} s{n} 50']
  lines += [f'Rx{n} s{n} {n} 22',f'C{n} {n} 0 {c}p',f'I{n} 0 {n} 5u',f'.save V({n})',
   f'.meas tran h{n} FIND V({n}) AT=4n',f'.meas tran f{n} FIND V({n}) AT=105.05n',
   f'.meas tran l{n} FIND V({n}) AT=1005.05n']
lines+=['.options reltol=.0001','.tran 0 1.01u 0 200p','.end']
Path('horlogeH95.cir').write_text('\n'.join(lines)+'\n')
