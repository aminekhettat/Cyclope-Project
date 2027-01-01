"""Chronologie H111. Les intervalles en microsecondes sont des niveaux hauts."""
from itertools import product
from pathlib import Path
arm=[(5,6)]
go=[(5,6),(44,90)]
release=[(45,100)]
modes={
 'normal':(go,release),
 'cas12':(go+[(42,42.5)],release),
 '38_seul':(arm+[(10,11),(20,21),(40,90)],[]),
 '12_seul':(arm,[(12,90)]),
 '12_coince_haut':(go,[(1,170)]),
 '38_coince_haut':([(5,175)],release),
 '12_coince_bas':(go,[]),
 '38_coince_bas':([],release),
 'perte_avant':(arm,[(22,170)]),
 'perte_apres':(go,release+[(102,170)]),
 'parasite_arret':(go+[(112,113)],release+[(102,170)]),
 'sans_premier':([(44,90)],release),
 'double_defaut':([(5,90)],[(1,170)]),
 'bref_12':(arm,[(10,12)]),
 'ordre_court':(arm+[(44,49)],release),
 'retour_vite':(go,release+[(100.1,170)]),
}
def cases():
 for i,(name,c) in enumerate(product(modes,(0,1))):
  yield dict(i=i,mode=name,coin=c)
def pulse(seq,inverse=False):
 p=f'0 {int(inverse)}'
 for a,b in sorted(seq):
  p+=f' {a}u {int(inverse)} {a+.002}u {int(not inverse)} {b}u {int(not inverse)} {b+.002}u {int(inverse)}'
 return 'PWL('+p+')'
def build():
 a=['* H111 D2=ARM, CLK2=delayed(RUN AND req), CLR2=RUN AND req. Stable supplies.',
 '.options method=gear reltol=.0005','Vun un 0 1',
 'Vclear clear 0 PWL(0 1 2u 1 2.01u 0 176u 0 176.01u 1)']
 for c in (0,1):
  a.extend([f'.model pin{c} SW(Ron={(20,65)[c]} Roff=1G Vt=.5)',
    f'.model seuil{c} SW(Ron=1 Roff=1G Vt={(1.345,1.52)[c]} Vh={(.155,.68)[c]})',
    f'.model ent{c} SW(Ron=1 Roff=1G Vt={(1.4,1.505)[c]} Vh={(.2,.815)[c]})'])
 for x in cases():
  i=x['i'];c=x['coin'];u,v=modes[x['mode']]
  io=(2.884,2.673)[c];w=(3.465,3.094)[c]
  a.extend([f'Vio{i} v{i} 0 {io}',f'Varm{i} arm{i} 0 {pulse(u)}',
    f'Vcmd{i} cmd{i} 0 {pulse(v,True)}',
    f'Sod{i} req{i} 0 cmd{i} 0 pin{c}',f'Rpu{i} v{i} req{i} {(4653,4747)[c]}',
    f'Cin{i} req{i} 0 {(15,60)[c]}p',f'Sin{i} un in{i} req{i} 0 seuil{c}',f'Ri{i} in{i} 0 100k',
    f'Aone{i} un 0 arm{i} 0 clear na{i} run{i} 0 DFLOP Vhigh=1 Td=40n Trise=1n',
    f'Bclr{i} y{i} 0 V=V(in{i})*V(run{i})*{w}',
    f'Rdel{i} y{i} rc{i} {(4653,4747)[c]}',f'Cdel{i} rc{i} 0 {(4465,4935)[c]}p',
    f'Sen{i} un clk{i} rc{i} 0 ent{c}',f'Re{i} clk{i} 0 100k',
    f'Bz{i} z{i} 0 V=1-V(in{i})*V(run{i})',
    f'Atwo{i} arm{i} 0 clk{i} 0 z{i} nb{i} q{i} 0 DFLOP Vhigh=1 Td=40n Trise=1n',
    f'Skill{i} rst{i} 0 nb{i} 0 pin{c}',f'Rr{i} v{i} rst{i} {(1485,1515)[c]}',
    f'Cr{i} rst{i} 0 {(50,160)[c]}p',
    f'.save V(rst{i}) V(run{i}) V(req{i}) V(clk{i}) V(rc{i}) V(q{i}) V(arm{i})',
    f'.meas tran avant{i} MAX V(rst{i}) FROM 0 TO 44u',
    f'.meas tran actif{i} MAX V(rst{i}) FROM 44u TO 99u',
    f'.meas tran apres{i} MAX V(rst{i}) FROM 101u TO 175u',
    f'.meas tran fin{i} FIND V(rst{i}) AT=179u',
    f'.meas tran run{i} FIND V(run{i}) AT=110u'])
  if x['mode'] in ('normal','cas12'):
   a.extend([f'.meas tran clk{i} WHEN V(clk{i})=.5 RISE=1',
    f'.meas tran haut{i} WHEN V(rst{i})={io*.8} RISE=1',
    f'.meas tran bas{i} WHEN V(rst{i})=.4 FALL=1 TD=99u'])
 Path('armH111.cir').write_text('\n'.join(a+['.tran 0 180u 0 10n','.end','']))
if __name__=='__main__':build()
