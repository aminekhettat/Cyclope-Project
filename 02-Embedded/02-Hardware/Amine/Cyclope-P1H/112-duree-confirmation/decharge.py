"""Entrée physique de GPIO38. Diode linéarisée et deux extrêmes disjoints de pilote."""
from pathlib import Path
from itertools import product
from banc import pulse,salve
def cases():
 for j,(r,c,mode) in enumerate(product((0,100,220,330),(0,1),('normal','flottant','V33_nul','salve_90','salve_99','salve_50'))):
  yield dict(i=j,R=r,coin=c,mode=mode)
def build():
 a=['* H112 charge and reverse discharge to GPIO38. R=0 means branch omitted.',
 '.options method=gear reltol=.0005',
 'Vact act 0 '+pulse([(1,91)]),'Vprobe probe 0 '+pulse([(1,91)]),
 'Vlost lost 0 '+pulse([(0.1,91)])]
 for c in (0,1):
  a.extend([f'.model pin{c} SW(Ron={(20,65)[c]} Roff=1G Vt=.5)',
    f'.model d{c} D(Ron=5 Roff=1G Vfwd={(.15,.35)[c]})'])
 for h in (50,90,99):a.append(f'Vb{h} b{h} 0 '+pulse(salve(h/100,1-h/100,44)))
 for x in cases():
  i=x['i'];r=x['R'];c=x['coin'];m=x['mode']
  v=(3.465,3.094)[c];src='b'+m[-2:] if m.startswith('salve') else 'act'
  ctl='lost' if m in ('flottant','V33_nul') else 'one'
  a.extend([f'B{i} u{i} 0 V=V({src})*{v}',f'S{i} u{i} a{i} {ctl} 0 pin{c}',
    f'Rp{i} a{i} 0 {(4747,4653)[c]}',f'Ca{i} a{i} 0 {(15,60)[c]}p',
    f'R{i} a{i} h{i} {(4653,4747)[c]}',f'C{i} h{i} 0 {(4465,4935)[c]}p',
    f'Rsh{i} h{i} k{i} {r if r else "1G"}',f'D{i} k{i} a{i} d{c}',
    f'Vrail{i} rail{i} 0 PWL(0 {v} 91u {v} 91.002u {0 if m=="V33_nul" else v})',
    f'Bcl{i} a{i} 0 I=max(0,(V(a{i})-V(rail{i})-.3)/25)',
    f'Bch{i} h{i} 0 I=max(0,(V(h{i})-V(rail{i})-.3)/25)',
    f'Bs{i} ret{i} 0 V=max(0,(V(a{i})-V(rail{i})-.3)/25)+max(0,(V(h{i})-V(rail{i})-.3)/25)',
    f'.save V(h{i}) V(a{i}) V(ret{i}) I(Rsh{i})',
    f'.meas tran pic{i} MAX V(h{i}) FROM 1u TO 91u',
    f'.meas tran ligne{i} MAX V(a{i}) FROM 91.1u TO 93u',
    f'.meas tran diode{i} MAX I(Rsh{i}) FROM 90.99u TO 99u',
    f'.meas tran injection{i} MAX V(ret{i}) FROM 91u TO 99u',
    f'.meas tran charge{i} INTEG V(ret{i}) FROM 91u TO 160u',
    f'.meas tran residu{i} FIND V(h{i}) AT=160u'])
  if m=='normal':
   a.extend([f'.meas tran monte{i} WHEN V(h{i})={(1.2,2.32)[c]} RISE=1',
    f'.meas tran chute{i} WHEN V(h{i})=.69 FALL=1 TD=90u'])
 Path('dechargeH112.cir').write_text('\n'.join(a+['Vone one 0 1','.tran 0 165u 0 10n','.end','']))
if __name__=='__main__':build()
