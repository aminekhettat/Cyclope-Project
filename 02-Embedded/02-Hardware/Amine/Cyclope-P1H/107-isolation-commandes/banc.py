"""Comparaison des commandes ouvertes et des retours en défaut."""
import itertools, math
from pathlib import Path
mux={'direct':(.01,0,0),'1511':(4.5,6,.055),'1574':(4.5,12,.350)}
def bus():
 for i,(m,c,v,r,sink) in enumerate(itertools.product(mux,(35,75,120),(2.673,2.884),(1485,1515),('esp','ack','faible'))):
  yield dict(i=i,m=m,pF=c,V=v,R=r,sink=sink)
def perte():
 for i,(m,rc,delay) in enumerate(itertools.product(mux,((1,16),(6,44),(33,44)),(0,20,100))):
  yield dict(i=i,m=m,R=rc[0],C=rc[1],us=delay)
def build():
 a=['* H107 SCCB - open drain release','.options reltol=.0001']
 for x in bus():
  i=x['i'];r,c,_=mux[x['m']];v=x['V'];k=(x['pF']+c)/2
  p=f'p{i}';e=f'e{i}';n=e if x['sink']=='esp' else p
  z=dict(esp=65,ack=150,faible=250)[x['sink']]
  a.extend([f'V{i} u{i} 0 {v}',f'R{i} u{i} {p} {x["R"]}',f'Ra{i} {p} {e} {r}',
   f'C{i} {p} 0 {k}p',f'Ca{i} {e} 0 {k}p',f'Rz{i} {n} 0 R=if(time<100n,{z},1G)',
   f'.save V({e}) V({p})',f'.meas tran bas{i} FIND V({p if n==e else e}) AT=50n',
   f'.meas tran tr{i} TRIG V({e}) VAL={v*.3} RISE=1 TARG V({e}) VAL={v*.7} RISE=1',
   f'.meas tran haut{i} WHEN V({e})={.75*3.465} RISE=1'])
 Path('sccbH107.cir').write_text('\n'.join(a+['.tran 0 1u 0 .5n','.end','']))
 a=['* H107 V33 collapse with IO maintained','.options reltol=.0001']
 for x in perte():
  i=x['i'];r,c,t=mux[x['m']];n=f'v{i}'
  cut=1e5 if not t else x['R']*x['C']*math.log(3.3/3)+x['us']+t
  a.extend([f'C{i} {n} 0 {x["C"]}u IC=3.3',f'R{i} {n} 0 {x["R"]}',
    f'V{i} a{i} 0 PWL(0 1 {cut}u 1 {cut+.001}u 0)',
    f'B{i} q{i} 0 V=4*max(0,(2.884-V({n})-.3)/{1550+r})*V(a{i})',
    f'G{i} 0 {n} q{i} 0 1',f'.save V({n}) V(q{i})',f'.meas tran pic{i} MAX V(q{i})',
    f'.meas tran charge{i} INTEG V(q{i})',f'.meas tran fin{i} FIND V({n}) AT=10m'])
 Path('isoH107.cir').write_text('\n'.join(a+['.tran 0 10m 0 .5u uic','.end','']))
if __name__=='__main__':build()
