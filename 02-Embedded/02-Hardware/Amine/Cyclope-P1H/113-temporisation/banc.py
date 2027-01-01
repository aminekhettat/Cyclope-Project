"""Chronologie en ms. Les transitions du temporisateur sont précalculées, le chemin ouvert est simulé."""
from pathlib import Path
from itertools import product
def modes():
 p=[(5.05,5.051)];go=[(38.1,70.1)];rel=[(38,93)]
 return {
  'nominal':(p+go,rel,[]),
  'manque':(go,rel,[]),
  'tardif':(go,[(38.2,93)],[]),
  'perte12':(p,rel,[]),
  'coince_depart':([(5.05,92)],rel,[]),
  'coince_avant':(p+[(35,92)],rel,[]),
  'salve_1ms_fusion':(p+[(38.1,39.1)],rel,[]),
  'salve_15ms_fusion':(p+[(38.1,53.1)],rel,[]),
  'salve_35ms_fusion':(p+[(38.1,73.1)],rel,[]),
  'arret':(p+go,rel+[(93.05,110)],[]),
  'ordre_interrompu':(p+[(38.1,38.6),(38.7,39.2)],rel,[]),
  'V33_creux':(p+go,rel,[(38.5,38.65)]),
  'V33_apres':(p+go,rel,[(69,69.2)]),
  'defaut_reprise':(p+[(38.1,115)],rel+[(95,110)],[(94,96)]),
 }
def cases():
 for i,(name,ct,c) in enumerate(product(modes(),('ouvert','130p'),(0,1))):
  yield dict(i=i,mode=name,ct=ct,coin=c,td_ms={'ouvert':(12,28),'130p':(.75,1.75)}[ct][c])
def chrono(x):
 arm,req,creux=modes()[x['mode']]
 valid=[]
 for a,b in arm:
  start=a
  for lo,hi in creux:
   if hi<=a or lo>=b:continue
   if lo+.020>start+x['td_ms']:valid.append((start+x['td_ms'],lo+.020))
   start=hi
  if b>start+x['td_ms']:valid.append((start+x['td_ms'],b+.00015))
 return arm,req,valid
def pulse(seq,inv=False):
 p=f'0 {int(inv)}'
 for a,b in seq:p+=f' {a}m {int(inv)} {a+.000002}m {int(not inv)} {b}m {int(not inv)} {b+.000002}m {int(inv)}'
 return 'PWL('+p+')'
def build(inverse=False):
 a=['* H113 3808 output from scheduled MR and SENSE events, two FF and physical reset',
 '.options method=gear reltol=.0002','Vun un 0 1',
 'Vclear clear 0 PWL(0 1 5m 1 5.000002m 0 112m 0 112.000002m 1)']
 for c in (0,1):
  a.extend([f'.model pin{c} SW(Ron={(20,65)[c]} Roff=1G Vt=.5)',
    f'.model out{c} SW(Ron={(50,400)[c]} Roff=1G Vt=.5)',
    f'.model ent{c} SW(Ron=1 Roff=1G Vt={(.945,1.505)[c]} Vh={(.255,.815)[c]})'])
 for x in cases():
  i=x['i'];c=x['coin'];arm,req,valid=chrono(x);io=(2.884,2.673)[c]
  a.extend([f'Vcmd{i} a{i} 0 {pulse(arm)}',f'Vreq{i} req{i} 0 {pulse(req)}',
    f'Vdd{i} v{i} 0 {(3.465,3.094)[c]}',f'Vrst{i} m{i} 0 {pulse(valid,True)}',
    f'Sod{i} k{i} 0 m{i} 0 out{c}',f'R{i} v{i} k{i} {(9900,10100)[c]}',f'C{i} k{i} 0 {(15,60)[c]}p',
    f'S{i} un clk{i} k{i} 0 ent{c}',f'Rz{i} clk{i} 0 100k',
    f'Bd{i} data{i} 0 V=if(V(req{i})>.5,V(run{i}),1)',
    f'Binv{i} inv{i} 0 V=1-V(a{i})',
    f'Aone{i} un 0 inv{i} 0 clear na{i} run{i} 0 DFLOP Vhigh=1 Td=40n Trise=1n' if inverse else f'Aone{i} data{i} 0 a{i} 0 clear na{i} run{i} 0 DFLOP Vhigh=1 Td=40n Trise=1n',
    f'Bz{i} z{i} 0 V=1-V(req{i})*V(run{i})',
    f'Atwo{i} a{i} 0 clk{i} 0 z{i} nb{i} q{i} 0 DFLOP Vhigh=1 Td=40n Trise=1n',
    f'Skill{i} rst{i} 0 nb{i} 0 pin{c}',f'Rr{i} io{i} rst{i} {(1485,1515)[c]}',
    f'Vio{i} io{i} 0 {io}',f'Cr{i} rst{i} 0 {(50,160)[c]}p',
    f'.save V(clk{i}) V(rst{i}) V(k{i}) V(q{i}) V(run{i})',
    f'.meas tran avant{i} MAX V(rst{i}) FROM 1u TO 38m',
    f'.meas tran pic{i} MAX V(rst{i}) FROM 38m TO 92.99m',
    f'.meas tran apres{i} MAX V(rst{i}) FROM 93.01m TO 111m',
    f'.meas tran bas{i} FIND V(rst{i}) AT=93.01m',
    f'.meas tran creux{i} FIND V(rst{i}) AT=69.1m'])
  if x['mode']=='nominal':
   a.extend([f'.meas tran haut{i} WHEN V(rst{i})=2.3 RISE=1',f'.meas tran clk{i} WHEN V(clk{i})=.5 RISE=1'])
 Path('inverseH113.cir' if inverse else 'directH113.cir').write_text('\n'.join(a+['.tran 0 114m 0 10u','.end','']))
if __name__=='__main__':build();build(True)
