"""Lignes séparées. SDA et SCL ont le même modèle de sortie OD."""
from pathlib import Path
lines=['* OD switched 2.8V, worst VDD ESP 3.465 V. No live pullup to 3.3V.',
'Vio io 0 2.716','Vdrive drv 0 PWL(0 1 1u 1 1.002u 0 3u 0 3.002u 1)',
'.model drain SW(Ron=50 Roff=1T Vt=.5 Vh=0)']
for r in [1000,1500,2200,3300]:
 for c in [35,75,120]:
  for role,weak in [('sda',1e12),('scl',1e12),('pwd',45000),('rst',1e12)]:
   n=f'{role}{r}c{c}'
   lines.extend([f'R{n} io {n} {r*1.01}',f'Rw{n} {n} 0 {weak}',f'S{n} {n} 0 drv 0 drain',f'C{n} {n} 0 {c}p',f'I{n} {n} 0 1u',f'.save V({n})'])
lines.extend(['.options plotwinsize=0','.tran 0 4u 0 1n','.end'])
Path('odH85.cir').write_text('\n'.join(lines)+'\n')
