"""Étude du délai long et de la marge haute. R113 = 4,7 kΩ entre condensateur et CLK2."""
from pathlib import Path
from itertools import product
def cases():
 for j,(r,c,mode) in enumerate(product((4700,47000,100000),(0,1),('normal','45us','100us','salve','longue','coince','retour'))):
  yield dict(i=j,R=r,coin=c,mode=mode)
def build():
 a=['* H112 WROOM loaded output envelope. GPIO12 released at 100us. RUN prepared.',
 '.options method=gear reltol=.0002','Vun un 0 1',
 'Vclear clear 0 PWL(0 1 100u 1 100.002u 0 1950u 0 1950.002u 1 2050u 1 2050.002u 0)',
 'Vnorm norm 0 PWL(0 0 5u 0 5.005u 1 6u 1 6.005u 0 102u 0 102.005u 1 1702u 1 1702.005u 0)',
 'Vcourt court 0 PULSE(0 1 102u 5n 5n 44.995u 10m)',
 'Vmoy moy 0 PULSE(0 1 102u 5n 5n 99.995u 10m)',
 'Vtrain train 0 PULSE(0 1 102u 2n 2n 898n 1u 45)',
 'Vlong lg 0 PULSE(0 1 102u 2n 2n 8.998u 10u 100)',
 'Vstuck st 0 PWL(0 0 5u 0 5.002u 1)',
 'Vret ret 0 PWL(0 0 102u 0 102.005u 1 1702u 1 1702.005u 0 2060u 0 2060.005u 1 2650u 1 2650.005u 0)']
 for c in (0,1):
  a.append(f'.model ent{c} SW(Ron=1 Roff=1G Vt={(.945,1.505)[c]} Vh={(.255,.815)[c]})')
 for x in cases():
  i=x['i'];c=x['coin'];m=x['mode']
  src={'normal':'norm','45us':'court','100us':'moy','salve':'train','longue':'lg','coince':'st','retour':'ret'}[m]
  hi=(3.465,.8*3.094)[c];lo=(.1,0)[c]
  a.extend([f'B{i} a{i} 0 V={lo}+({hi}-{lo})*V({src})',
    f'R{i} a{i} h{i} {x["R"]*(.99 if not c else 1.01)}',f'C{i} h{i} 0 {(4465,4935)[c]}p',
    f'Rx{i} h{i} k{i} {(4653,4747)[c]}',f'Ck{i} k{i} 0 {(5,15)[c]}p',f'I{i} k{i} 0 {(-1,1)[c]}u',
    f'S{i} un clk{i} k{i} 0 ent{c}',f'Rz{i} clk{i} 0 100k',
    f'At{i} {src} 0 clk{i} 0 clear nb{i} q{i} 0 DFLOP Vhigh=1 Td=40n Trise=1n',
    f'.save V(k{i}) V(q{i})',f'.meas tran pic{i} MAX V(k{i}) FROM 1u TO 1900u',
    f'.meas tran ok{i} MAX V(q{i}) FROM 100u TO 1900u',
    f'.meas tran apres{i} MAX V(q{i}) FROM 2051u TO 2750u',
    f'.meas tran repos{i} FIND V(k{i}) AT=1999u'])
  if m=='normal':a.append(f'.meas tran t{i} WHEN V(q{i})=.5 RISE=1')
 Path('longH112.cir').write_text('\n'.join(a+['.tran 0 2800u 0 100n','.end','']))
if __name__=='__main__':build()
