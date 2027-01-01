"""Comparaison des commandes ouvertes et des retours en défaut."""
import itertools, math
from pathlib import Path
mux={'1574boucle':(4.5,18,.350)}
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
 Path('sccbH108.cir').write_text('\n'.join(a+['.tran 0 1u 0 .5n','.end','']))
if __name__=='__main__':build()
