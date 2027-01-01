"""Dernière impulsion XCLK et coupure asynchrone de la permission."""
from pathlib import Path
from itertools import product
def cases():
 for i,(p,c,skew) in enumerate(product((1,3,7,10,15,20,25),(15,30),(-6.3,0,6.3))):
  yield dict(i=i,phase_ns=p,pF=c,ecart_ns=skew)
def build():
 a=['* H110 last pulse at 24MHz, 25 ohm source and 22 ohm series',
 '.options reltol=.0001']
 for x in cases():
  i=x['i'];w=max(0,min(x['phase_ns'],1000/48)+x['ecart_ns'])
  a.extend([f'V{i} a{i} 0 PULSE(0 {2.8 if w else 0} 10n .2n .2n {max(.001,w-.2)}n 100n)',
   f'R{i} a{i} b{i} 47',f'T{i} b{i} 0 x{i} 0 Z0=50 Td=226p',f'C{i} x{i} 0 {x["pF"]}p',
   f'B{i} h{i} 0 V=if(V(x{i})>1.96,1,0)',f'.save V(x{i}) V(h{i})',
   f'.meas tran pic{i} MAX V(x{i})',f'.meas tran bas{i} MIN V(x{i})',f'.meas tran haut{i} INTEG V(h{i})'])
 Path('xclkH110.cir').write_text('\n'.join(a+['.tran 0 60n 0 10p','.end','']))
if __name__=='__main__':build()
