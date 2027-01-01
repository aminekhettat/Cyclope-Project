"""Rejeu de défaut après effacement court ou long et contrôle de la durée avant réautorisation."""
from pathlib import Path
import banc
def cases():
 for i,(t,c,mode) in enumerate(banc.product((5,20,40,80,150),(0,1),('normal','relache','core','retard'))):
  yield dict(i=i,maintien_us=t,coin=c,mode=mode)
def build():
 a=['* H111 recovery: output of U110 low at 100us. Second request arrives after t.',
 '.options method=gear reltol=.0005','Vun un 0 1']
 for c in (0,1):
  a.append(f'.model ent{c} SW(Ron=1 Roff=1G Vt={(1.4,1.505)[c]} Vh={(.2,.815)[c]})')
 for x in cases():
  i=x['i'];c=x['coin'];m=x['mode'];d=100+x['maintien_us']
  v=(3.465,3.094)[c]
  # U110 est haut si GPIO12 libéré et RUN toujours présent.
  y=[(1,100)]+([] if m=='core' else [(d,330)])
  arm=[(2,70)]+([] if m=='relache' else [(d+(10 if m=='retard' else 2),d+60)])
  a.extend([f'Vy{i} y{i} 0 {banc.pulse(y)}',f'Vd{i} d{i} 0 {banc.pulse(arm)}',
   f'Brc{i} src{i} 0 V=V(y{i})*{v}',f'Rdel{i} src{i} rc{i} {(4653,4747)[c]}',f'Cdel{i} rc{i} 0 {(4465,4935)[c]}p',
   f'Sen{i} un clk{i} rc{i} 0 ent{c}',f'Re{i} clk{i} 0 100k',
   f'Bz{i} z{i} 0 V=1-V(y{i})',
   f'Atwo{i} d{i} 0 clk{i} 0 z{i} nb{i} q{i} 0 DFLOP Vhigh=1 Td=40n Trise=1n',
   f'.save V(rc{i}) V(q{i}) V(clk{i})',
   f'.meas tran avant{i} FIND V(q{i}) AT=95u',f'.meas tran bas{i} FIND V(q{i}) AT=101u',
   f'.meas tran rc{i} FIND V(rc{i}) AT={d-.01}u',
   f'.meas tran fin{i} FIND V(q{i}) AT={d+65}u'])
 Path('repriseH111.cir').write_text('\n'.join(a+['.tran 0 335u 0 25n','.end','']))
if __name__=='__main__':build()
