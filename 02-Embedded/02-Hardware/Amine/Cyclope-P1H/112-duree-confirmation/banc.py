"""Comparer trois chemins de confirmation, avec RUN déjà armé sauf cas explicite."""
from itertools import product
from pathlib import Path
def salve(h,l,n):
 return [(47+k*(h+l),47+k*(h+l)+h) for k in range(n)]
modes={'normal':[(47,97)],'court':[(47,52)],'cas12':[(46,46.5),(47,97)],
 'perte_rapide':[(57.65,58.15)],'perte_lente':[(77.7,78.2)],
 'salve_50':salve(.5,.5,45),'salve_90':salve(.9,.1,45),'salve_10':salve(.5,4.5,10),
 'sans_premier':[(47,97)],'coince':[(5,125)],'perte_seule':[],
 'apres':[(47,97),(138,138.5)],'bref_1':[(47,48)],'retard':[(60,100)]}
def pulse(seq):
 p='0 0'
 for a,b in seq:
  p+=f' {a}u 0 {a+.002}u 1 {b}u 1 {b+.002}u 0'
 return 'PWL('+p+')'
def cases():
 for j,(nom,c) in enumerate(product(modes,(0,1))):
  yield dict(i=j,mode=nom,coin=c)
def build():
 a=['* H112 WROOM ARM38. Stable rails. GPIO12 release represented after threshold crossing.',
 '.options method=gear reltol=.0005','Vun un 0 1','Vclear clear 0 PWL(0 1 1u 1 1.002u 0)',
 'Vreq req 0 '+pulse([(45,105),(125,175)])]
 for c in (0,1):
  a.append(f'.model ent{c} SW(Ron=1 Roff=1G Vt={(1.4,1.505)[c]} Vh={(.2,.815)[c]})')
 for x in cases():
  i=x['i'];c=x['coin'];m=x['mode']
  seq=([] if m in ('sans_premier','coince') else [(5,6)])+modes[m]
  v=(3.465,3.094)[c]
  a.extend([f'Varm{i} arm{i} 0 {pulse(seq)}',f'Bd{i} data{i} 0 V=if(V(req)>.5,V(run{i}),1)',
    f'Aone{i} data{i} 0 arm{i} 0 clear na{i} run{i} 0 DFLOP Vhigh=1 Td=40n Trise=1n',
    f'Bz{i} z{i} 0 V=1-V(req)*V(run{i})',
    f'By{i} y{i} 0 V=(1-V(z{i}))*{v}',f'Bu{i} u{i} 0 V=V(arm{i})*{v}'])
  for tag,src,r in [('a','y',(4653,4747)[c]),('b','u',(990,1010)[c]),('c','u',(4653,4747)[c])]:
   n=f'{tag}{i}'
   a.extend([f'R{n} {src}{i} v{n} {r}',f'C{n} v{n} 0 {(4465,4935)[c]}p',
    f'S{n} un h{n} v{n} 0 ent{c}',f'Rz{n} h{n} 0 100k'])
  for tag,d,clk in [('ref','arm','ha'),('plus','hb','ha'),('depl','arm','hc')]:
   n=f'{tag}{i}'
   a.extend([f'At{n} {d}{i} 0 {clk}{i} 0 z{i} nb{n} q{n} 0 DFLOP Vhigh=1 Td=40n Trise=1n',
    f'.save V(q{n})',f'.meas tran pic{n} MAX V(q{n}) FROM 2u TO 104u',
    f'.meas tran fin{n} MAX V(q{n}) FROM 106u TO 174u'])
   if m=='normal':a.append(f'.meas tran t{n} WHEN V(q{n})=.5 RISE=1')
  a.extend([f'.save V(vc{i}) V(hc{i})',f'.meas tran vmax{i} MAX V(vc{i}) FROM 45u TO 104u'])
 Path('dureeH112.cir').write_text('\n'.join(a+['.tran 0 180u 0 10n','.end','']))
if __name__=='__main__':build()
