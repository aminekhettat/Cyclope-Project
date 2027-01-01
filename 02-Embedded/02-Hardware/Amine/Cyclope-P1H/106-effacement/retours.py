"""Calcul pessimiste des commandes restant reliées à DOVDD après perte du convertisseur."""
import itertools
from pathlib import Path
def cases():
 for j,(r,c,mode,pads) in enumerate(itertools.product((1,6,33),(16,44),('maintien','coupure','rapide'),(2,3,4))):
  yield dict(n=j,R=r,C=c,io=mode,pads=pads)
def build():
 s=['* H106 V33 collapse with clamped SCCB and RESETB, PWDN possible fourth path',
    '.options reltol=.0001']
 for x in cases():
  j=x['n'];node=f'v{j}'
  src={'maintien':'2.884','coupure':'2.884*exp(-max(0,time-10u)/150u)','rapide':'2.884*exp(-time/150u)'}[x['io']]
  s+=[f'C{j} {node} 0 {x["C"]}u IC=3.3',f'R{j} {node} 0 {x["R"]}',
    f'B{j} q{j} 0 V={x["pads"]}*max(0,({src}-V({node})-.3)/1550)',
    f'G{j} 0 {node} q{j} 0 1',
    f'.meas tran pic{j} MAX V(q{j})',
    f'.meas tran charge{j} INTEG V(q{j})',
    f'.meas tran fin{j} FIND V({node}) AT=10m',
    f'.meas tran seuil{j} WHEN V({node})=3 FALL=1',
    f'.save V({node}) V(q{j})']
 Path('v33H106.cir').write_text('\n'.join(s+['.tran 0 10m 0 .5u uic','.end','']))
if __name__=='__main__':build()
