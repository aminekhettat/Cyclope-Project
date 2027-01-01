"""Repartir à charge par période constante. Ne pas additionner la moyenne."""
from pathlib import Path
src=Path('Bus.cir').read_text().splitlines()
for name,step in [('Front',.25),('FrontFin',.125)]:
 lines=[f'H174 enveloppe horloge 20MHz {name}']
 for l in src[1:]:
  if l.startswith('IaU161 '):
   assert abs(float(l.split()[-1])*50e-9-86.8e-12)<1e-18
   l=f'IaU161 oU161 gU161 PULSE(0 {86.8e-12/3e-9} 1n .5n .5n 2.5n 50n)'
  if l.startswith('I95 '):
   assert abs(float(l.split()[-1])*2-2.8/990)<1e-12
   l=f'I95 oU161 g95 PULSE(0 {2.8/990} 1n 1n 1n 24n 50n)'
  if l.startswith('.tran '):l=f'.tran 0 35u 0 {step}n'
  if l=='.end':
   lines.append('.save I(IaU161) I(I95) V(ji) V(ret) '+' '.join('V(o'+u+') V(g'+u+')' for u in ['U95','U96','U97','U109','U161']))
   for n in ('IaU161','I95'):
    lines.append(f'.meas tran avg{n} AVG I({n}) FROM 30u TO 35u')
   lines.append('.meas tran avgmodule AVG V(ji,ret) FROM 30u TO 35u')
  lines.append(l)
 Path(name+'.cir').write_text('\n'.join(lines)+'\n')
