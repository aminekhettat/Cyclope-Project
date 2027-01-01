"""Entrée MR polarisée, sortie open drain et courant de repos. Alimentation V33 commune."""
from pathlib import Path
from itertools import product
def cases():
 for i,(r,c,mode) in enumerate(product((10000,47000,100000),(0,1),('normal','flottant','trou10','trou100','trou1000'))):
  yield dict(i=i,R=r,coin=c,mode=mode)
def build():
 a=['* H113 input at pin MR and output at CLK2, independently forced test vectors.',
 '.options method=gear reltol=.0005','Vone un 0 1','Vlo lo 0 PWL(0 1 1u 1 1.002u 0 30u 0 30.002u 1)']
 for x in cases():
  i=x['i'];c=x['coin'];m=x['mode'];v=(3.465,3.094)[c];w=int(m[4:]) if m.startswith('trou') else 1000
  a.extend([f'Vdd{i} v{i} 0 {v}',f'Vdrv{i} d{i} 0 PWL(0 0 1u 0 1.002u {v} 5u {v} 5.002u 0 {5000+w}n 0 {5002+w}n {v})',
   f'Rdrv{i} d{i} a{i} {1e9 if m=="flottant" else (20,135)[c]}',
   f'Rpu{i} v{i} a{i} {(70000,90000)[c]}',f'Rpd{i} a{i} 0 {(4747,4653)[c]}',f'Ca{i} a{i} 0 {(15,60)[c]}p',
   f'Bdet{i} p{i} 0 V=if(V(a{i})<{.3*v},1,0)',
   f'Rout{i} v{i} k{i} {x["R"]*(.99 if not c else 1.01)}',f'Co{i} k{i} 0 {(15,60)[c]}p',
   f'Rsw{i} k{i} 0 R=if(V(lo)>.5,{(50,400)[c]},1G)',f'Il{i} k{i} 0 {(0,2)[c]}u',
   f'.save V(k{i}) V(a{i}) V(p{i}) I(Rout{i}) I(Rpu{i})',
   f'.meas tran bas{i} FIND V(a{i}) AT=.9u',f'.meas tran haut{i} FIND V(a{i}) AT=4u',
   f'.meas tran trou{i} INTEG V(p{i}) FROM 4u TO 7u',
   f'.meas tran veille{i} FIND I(Rout{i}) AT=.9u',f'.meas tran rappel{i} FIND I(Rpu{i}) AT=.9u',
   f'.meas tran clk{i} WHEN V(k{i})=2.32 RISE=1',f'.meas tran niveau{i} FIND V(k{i}) AT=29u'])
 Path('brochesH113.cir').write_text('\n'.join(a+['.tran 0 31u 0 1n','.end','']))
if __name__=='__main__':build()
