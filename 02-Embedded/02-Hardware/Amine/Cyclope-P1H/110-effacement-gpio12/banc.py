"""Trois modes d'effacement. Horloge ARM comprimée, DOVDD et V33 stables."""
from pathlib import Path
from itertools import product
def cases():
 for i,(mode,coin,duree) in enumerate(product(('Q2','commun','RC'),(0,1),(.1,1,25,100))):
  yield dict(i=i,mode=mode,coin=coin,duree_us=duree)
def build():
 a=['* H110 GPIO12 to CLR. All times in us except where specified.',
 '.options method=gear reltol=.0005','Vun un 0 1',
 'Ven en 0 PWL(0 0 1u 0 1.01u 1)',
 'Varm arm 0 PWL(0 0 100u 0 100.005u 1 101u 1 101.005u 0 110u 0 110.005u 1 111u 1 111.005u 0 235u 0 235.005u 1 236u 1 236.005u 0 330u 0 330.005u 1 331u 1 331.005u 0 340u 0 340.005u 1 341u 1 341.005u 0)']
 for c in (0,1):
  a.extend([f'.model pin{c} SW(Ron={(20,65)[c]} Roff=1G Vt=.5)',
    f'.model seuil{c} SW(Ron=1 Roff=1G Vt={(1.345,1.52)[c]} Vh={(.155,.68)[c]})',
    f'.model ent{c} SW(Ron=1 Roff=1G Vt={(1.4,1.505)[c]} Vh={(.2,.815)[c]})'])
 for x in cases():
  i=x['i'];c=x['coin'];m=x['mode'];d=120+x['duree_us']
  v=(2.884,2.673)[c];w=(3.094,3.465)[c]
  a.extend([f'Vio{i} v{i} 0 {v}',
    f'Vcmd{i} cmd{i} 0 PWL(0 1 2u 1 2.002u 0 120u 0 120.002u 1 {d}u 1 {d+.002}u 0)',
    f'Sod{i} req{i} 0 cmd{i} 0 pin{c}',f'Rpu{i} v{i} req{i} {(4653,4747)[c]}',
    f'Cin{i} req{i} 0 {(15,60)[c]}p',f'Sin{i} un in{i} req{i} 0 seuil{c}',f'Ri{i} in{i} 0 100k',
    f'Bclr{i} y{i} 0 V=V(in{i})*V(en)*{w}',
    f'Rdel{i} y{i} rc{i} {(9900,10100)[c]}',f'Cdel{i} rc{i} 0 {(4465,4935)[c]}p',
    f'Sen{i} un ena{i} rc{i} 0 ent{c}',f'Re{i} ena{i} 0 100k',
    f'Bz{i} z{i} 0 V=1-V(in{i})*V(en)',
    f'Ba{i} a{i} 0 V=1-V(ena{i})' if m=='RC' else
    (f'Ba{i} a{i} 0 V=1-V(en)' if m=='Q2' else f'Ba{i} a{i} 0 V=V(z{i})'),
    f'Aone{i} un 0 arm 0 a{i} na{i} run{i} 0 DFLOP Vhigh=1 Td=40n',
    f'Atwo{i} run{i} 0 arm 0 z{i} nb{i} q{i} 0 DFLOP Vhigh=1 Td=40n',
    f'Skill{i} rst{i} 0 nb{i} 0 pin{c}',f'Rr{i} v{i} rst{i} {(1485,1515)[c]}',
    f'Cr{i} rst{i} 0 {(50,160)[c]}p',
    f'.save V(rst{i}) V(q{i}) V(run{i}) V(req{i}) V(a{i}) V(z{i})'])
  for k,t in [('un',105),('deux',115),('arret',121),('avant',234),('bruit',239),('suiv',335),('fin',345)]:
   for label,node in [('r','rst'),('a','run')]:
    a.append(f'.meas tran {label}{k}{i} FIND V({node}{i}) AT={t}u')
  a.extend([f'.meas tran low{i} WHEN V(rst{i})=.4 FALL=1 TD=119u',
    f'.meas tran clr{i} WHEN V(z{i})=.5 RISE=1 TD=119u'])
 Path('armH110.cir').write_text('\n'.join(a+['.tran 0 346u 0 10n','.end','']))
if __name__=='__main__':build()
