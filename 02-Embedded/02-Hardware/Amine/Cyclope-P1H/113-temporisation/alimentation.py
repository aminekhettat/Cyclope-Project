"""Étude de la sortie du superviseur avant et après alimentation. Pilote RUN découplé du chemin CLK2."""
from pathlib import Path
from itertools import product
def cases():
 for j,(source,c,m) in enumerate(product(('V33','RUN'),(0,1),('normal','flottant','precharge','perte','indetermine'))):
  yield dict(i=j,source=source,coin=c,mode=m)
def build():
 a=['* H113 open drain. Compare CLK2 pullup to RUN and V33. MR internal bias and rapid collapse.',
 '.options method=gear reltol=.0002','Vzero zero 0 0','Vone un 0 1',
 'Vrun run 0 PWL(0 0 10u 0 10.04u 1 50u 1 50.04u 0)',
 'Vact act 0 PWL(0 1 20u 1 20.002u 0 40u 0 40.002u 1)',
 'Vpre pre 0 PWL(0 0 10.15u 0 10.152u 1 20u 1 20.002u 0 40u 0 40.002u 1)']
 for x in cases():
  i=x['i'];c=x['coin'];m=x['mode'];v=(3.465,3.094)[c];loss=m in ('perte','indetermine')
  out='pre' if m=='precharge' else ('zero' if m=='indetermine' else 'act')
  rail=f'{v}*exp(-max(0,time-30u)/{(1.6,16)[c]}u)' if loss else str(v)
  src=f'v{i}' if x['source']=='V33' else f'r{i}'
  a.extend([f'Bv{i} v{i} 0 V={rail}',f'Br{i} u{i} 0 V=V(run)*V(v{i})',
   f'Rdriver{i} u{i} r{i} {(35,135)[c]}',f'Rload{i} r{i} 0 100k',
   f'Rout{i} {src} k{i} {(9900,10100)[c]}',f'Co{i} k{i} 0 {(15,60)[c]}p',
   f'Rsw{i} k{i} 0 R=if(V({out})>.5,{(50,400)[c]},1G)',
   f'Bcl{i} k{i} 0 I=max(0,(V(k{i})-V(v{i})-.3)/25)',
   f'Bret{i} q{i} 0 V=max(0,(V(k{i})-V(v{i})-.3)/25)',
   f'Rmr{i} v{i} arm{i} {(70000,90000)[c]}',f'Rpd{i} arm{i} 0 {(4747,4653)[c]}',
   f'Rgpio{i} arm{i} 0 {1e9 if m=="flottant" else 65}',
   f'.save V(k{i}) V(q{i}) V(arm{i}) I(Rout{i}) I(Rmr{i})',
   f'.meas tran veille{i} FIND I(Rout{i}) AT=5u',f'.meas tran courant{i} FIND I(Rmr{i}) AT=5u',
   f'.meas tran avant{i} MAX V(k{i}) FROM 10u TO 12u',f'.meas tran haut{i} FIND V(k{i}) AT=29u',
   f'.meas tran fuite{i} MAX V(q{i}) FROM 30u TO 49u',f'.meas tran fin{i} FIND V(k{i}) AT=80u'])
 Path('alimH113.cir').write_text('\n'.join(a+['.tran 0 81u 0 5n','.end','']))
if __name__=='__main__':build()
