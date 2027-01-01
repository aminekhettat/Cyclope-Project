"""Comparer le courant capacitif et le temps de décharge si VIN est maintenu."""
from pathlib import Path
import itertools
def cases():
 for j,((part,rate,r),c,load) in enumerate(itertools.product([
 ('16B',12,.15),('16B',36,.15),('16C',1,.15),('16C',3.2,.15),
 ('17CT',1.1,.175),('17CT',1.9,.175)],(1.1,2,3.2),(.0128,.035))):
  yield dict(n=j,part=part,rate=rate,r=r,c=c,load=load)
def build(cases=cases,target='departH98.cir'):
 lines=['* H98 effective ramps, RC discharge and resistive camera load',
 '.model gate SW(Ron=1m Roff=1T Vt=.5 Vh=0)',
 '.model qod SW(Ron=1m Roff=1T Vt=-.5 Vh=0)',
 'Ven en 0 PWL(0 1 4m 1 4.0001m 0)']
 for x in cases():
  j=x['n']
  lines += [f'V{j} v{j} 0 PWL(0 0 10u 0 {10+2800/x["rate"]}u 2.8)',
   f'R{j} v{j} i{j} {x["r"]-.001:.6f}',f'S{j} i{j} o{j} en 0 gate',
   f'C{j} o{j} 0 {x["c"]}u',f'Rl{j} o{j} 0 {2.8/x["load"]:.9f}',
   f'Sq{j} o{j} q{j} 0 en qod',f'Rq{j} q{j} 0 149.999',
   f'.save V(o{j}) I(R{j})',
   f'.meas tran pic{j} MAX I(R{j}) FROM=0 TO=3.9m',
   f'.meas tran haut{j} WHEN V(o{j})=2.7 RISE=1',
   f'.meas tran bas{j} WHEN V(o{j})=.3 FALL=1']
 lines+=['.options reltol=.0001','.tran 0 5m 0 1u','.end']
 Path(target).write_text('\n'.join(lines)+'\n')
if __name__=='__main__':build()
