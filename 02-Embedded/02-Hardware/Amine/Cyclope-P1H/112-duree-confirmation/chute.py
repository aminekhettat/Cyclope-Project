"""Entrée Schmitt CLK2. Rampe exponentielle de V33, GPIO38 en haute impédance."""
from pathlib import Path
from itertools import product
def cases():
 for j,(r,c,tau) in enumerate(product((0,330,1000,4700),(0,1),(.002,1.6,16,264,1452))):
  yield dict(i=j,R=r,coin=c,tau_us=tau)
def build():
 a=['* H112 separate clamp currents. Worst precharge then loss of WROOM drive, modeled V33 forced.',
 '.options method=gear reltol=.0002','Vdrive ctl 0 PWL(0 1 1u 1 1.002u 0)']
 for c in (0,1):
  a.append(f'.model pin{c} SW(Ron={(20,65)[c]} Roff=1G Vt=.5)')
 for x in cases():
  i=x['i'];r=x['R'];c=x['coin'];v=(3.465,3.094)[c];vf=(.15,.3)[c];rc=(15,35)[c]
  a.extend([f'V{i} src{i} 0 {v}',f'Bv{i} v{i} 0 V={v}*exp(-max(0,time-1u)/{x["tau_us"]}u)',
    f'S{i} src{i} a{i} ctl 0 pin{c}',f'Rp{i} a{i} 0 {(4747,4653)[c]}',f'Ca{i} a{i} 0 {(15,60)[c]}p',
    f'R{i} a{i} h{i} {(4653,4747)[c]}',f'C{i} h{i} 0 {(4465,4935)[c]}p',
    f'Rx{i} h{i} k{i} {max(.05,r*.99)}',f'Ck{i} k{i} 0 {(5,15)[c]}p'])
  for tag in ('k','a'):
   n=tag+str(i)
   a.extend([f'B{n} q{n} 0 V=max(0,(V({n})-V(v{i})-{vf})/{rc})',f'G{n} {n} 0 q{n} 0 1',
    f'.save V(q{n})',f'.meas tran pic{n} MAX V(q{n})',f'.meas tran ch{n} INTEG V(q{n})'])
  a.extend([f'.save V(h{i}) V(k{i})',f'.meas tran fin{i} FIND V(k{i}) AT=151u'])
 Path('chuteH112.cir').write_text('\n'.join(a+['.tran 0 155u 0 10n','.end','']))
if __name__=='__main__':build()
