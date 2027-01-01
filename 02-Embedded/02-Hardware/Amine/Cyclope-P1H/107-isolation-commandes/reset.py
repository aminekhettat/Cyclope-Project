"""Perte de KILL lors de la panne, ou contention dans la branche de repos."""
from pathlib import Path
import itertools
def cases():
 for i,(mode,c,r) in enumerate(itertools.product(('ouvert','masse','limite'),(35,75,120),(30,65,150))):
  yield dict(i=i,mode=mode,pF=c,R=r)
def build():
 a=['* H107 passive hold, reset released by loss of KILL after disconnection','Vio u 0 2.884','Vesp h 0 3.465','.options reltol=.0001']
 for x in cases():
  i=x['i'];r=dict(ouvert=1e9,masse=4.5,limite=1004.5)[x['mode']]
  a+=[f'R{i} u a{i} 1485',f'C{i} a{i} 0 {x["pF"]}p IC=0',f'Rg{i} a{i} 0 {r}',
      f'Rh{i} h b{i} {x["R"]}',f'Rz{i} b{i} 0 {r}',f'.save V(a{i}) V(b{i})',
      f'.meas tran rst{i} FIND V(a{i}) AT=2u',f'.meas tran pin{i} FIND V(b{i}) AT=2u']
 Path('resetH107.cir').write_text('\n'.join(a+['.tran 0 2u 0 1n uic','.end','']))
if __name__=='__main__':build()
