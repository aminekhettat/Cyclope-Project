"""Chronologie des deux bascules avec préparation de 5 ms, 2 ms réservées au XCLK et maintien de 1,6 ms."""
from pathlib import Path
from itertools import product
from banc import pulse
def cases():
 for j,(c,m) in enumerate(product((0,1),('normal','parasite','coince','manque','tardif','reprise','relache','longue','salve','reset'))):
  yield dict(i=j,coin=c,mode=m)
def build():
 a=['* H112 logic plus physical timing node. Assumes healthy rails and measured XCLK valid from 5100us.',
 '.options method=gear reltol=.0002','Vun un 0 1',
 'Vclear clear 0 PWL(0 1 1u 1 1.01u 0 9300u 0 9300.01u 1)',
 'Vpacket packet 0 PULSE(0 1 7202u 5n 5n 8.995u 10u 100)',
 'Vsalve salve 0 PULSE(0 1 7202u 2n 2n 898n 1u 45)']
 for c in (0,1):
  a.extend([f'.model ent{c} SW(Ron=1 Roff=1G Vt={(.945,1.505)[c]} Vh={(.255,.815)[c]})',
    f'.model pin{c} SW(Ron={(20,65)[c]} Roff=1G Vt=.5)'])
 for x in cases():
  i=x['i'];c=x['coin'];m=x['mode']
  hi=(3.465,.8*3.094)[c];lo=(.1,0)[c]
  seq=[] if m in ('manque','coince','tardif') else [(5050,5051)]
  if m=='parasite':seq+=[(7201,7201.5)]
  if m=='coince':seq=[(5050,11100)]
  elif m not in ('relache','salve','longue'):seq+=[(7202,8802)]
  if m=='relache':seq+=[(7212.7,7213.2)]
  if m=='reprise':seq+=[(9150,11000)]
  t=7203 if m=='tardif' else 7200
  req=[(t,9000)]+([(9100,11100)] if m in ('reset','reprise') else [])
  src={'longue':'packet','salve':'salve'}.get(m,'zero')
  a.extend([f'Vcmd{i} cmd{i} 0 {pulse(seq)}',f'Vreq{i} req{i} 0 {pulse(req)}',
    f'Ba{i} a{i} 0 V=max(V(cmd{i}),V({src}))',
    f'B{i} u{i} 0 V={lo}+({hi}-{lo})*V(a{i})',
    f'R{i} u{i} h{i} {(46530,47470)[c]}',f'C{i} h{i} 0 {(4465,4935)[c]}p',
    f'Rx{i} h{i} k{i} {(4653,4747)[c]}',f'Ck{i} k{i} 0 {(5,15)[c]}p',f'I{i} k{i} 0 {(-1,1)[c]}u',
    f'S{i} un clk{i} k{i} 0 ent{c}',f'Rz{i} clk{i} 0 100k',
    f'Bd{i} data{i} 0 V=if(V(req{i})>.5,V(run{i}),1)',
    f'Aone{i} data{i} 0 a{i} 0 clear na{i} run{i} 0 DFLOP Vhigh=1 Td=40n Trise=1n',
    f'Bz{i} z{i} 0 V=1-V(req{i})*V(run{i})',
    f'Atwo{i} a{i} 0 clk{i} 0 z{i} nb{i} q{i} 0 DFLOP Vhigh=1 Td=40n Trise=1n',
    f'Skill{i} rst{i} 0 nb{i} 0 pin{c}',f'Rr{i} io{i} rst{i} {(1485,1515)[c]}',
    f'Vio{i} io{i} 0 {(2.884,2.673)[c]}',f'Cr{i} rst{i} 0 {(50,160)[c]}p',
    f'.save V(rst{i}) V(k{i}) V(q{i}) V(run{i})',
    f'.meas tran avant{i} MAX V(rst{i}) FROM 1u TO 7202u',
    f'.meas tran pic{i} MAX V(rst{i}) FROM 7202u TO 8999u',
    f'.meas tran apres{i} MAX V(rst{i}) FROM 9001u TO 11100u',
    f'.meas tran fin{i} FIND V(k{i}) AT=11000u'])
  if m in ('normal','parasite'):
   a.append(f'.meas tran haut{i} WHEN V(rst{i})=2.3 RISE=1')
 Path('cycleH112.cir').write_text('\n'.join(a+['Vzero zero 0 0','.tran 0 11200u 0 1u','.end','']))
if __name__=='__main__':build()
