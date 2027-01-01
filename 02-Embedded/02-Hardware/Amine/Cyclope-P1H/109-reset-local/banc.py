"""Maintien de RESETB pendant une perte de commande, DOVDD présent."""
from pathlib import Path
from itertools import product
def cases():
 for j,(mode,phase,corner,cap) in enumerate(product(('H60','local','local_EN','bloque'),('inhibe','GPIO12','capture'),(0,1),(0,470,2200))):
  yield dict(i=j,mode=mode,phase=phase,coin=corner,ajout_pF=cap)
def build():
 a=['* H109 local Schmitt NAND versus direct complementary output',
 '.options reltol=.0005 method=gear','.model od SW(Ron=65 Roff=1G Vt=.5)',
 'Vun un 0 1','Vch ch 0 PWL(0 1 1u 1 1.002u 0 4u 0 4.002u 1)',
 'Vpin pin 0 PWL(0 1 1u 1 1.002u 0)',
 'Vback back 0 PWL(0 0 4u 0 4.002u 1)',
 'Voff off 0 PWL(0 1 1u 1 1.012u 0)']
 for c in (0,1):
  a.extend([f'.model fet{c} NMOS(Level=1 Vto={(.45,.95)[c]} Kp={(1.2,.65)[c]} Rs=.25 Rd=.25 Is=1p)',
    f'.model seuil{c} SW(Ron=1 Roff=1G Vt={(1.55,1.225)[c]} Vh={(.39,.645)[c]})'])
 for x in cases():
  i=x['i'];c=x['coin'];m=x['mode'];ph=x['phase'];high=ph!='inhibe'
  v=(2.716,2.884)[c];r=(4653,4747)[c];cp=(15,60)[c]
  a.extend([f'Vio{i} v{i} 0 {v}',f'Vini{i} ini{i} 0 {3.465 if high else 0}',
   f'Vfin{i} fin{i} 0 {3.465 if high and m=="bloque" else 0}',
   f'Sa{i} ini{i} q{i} {"un" if m in ("bloque","local_EN") else "pin"} 0 od',
   f'Sb{i} fin{i} q{i} {"0" if m=="local_EN" else "back"} 0 od',
   f'Rq{i} q{i} 0 {r}',f'Cq{i} q{i} 0 {cp}p',
   f'Sq{i} un z{i} q{i} 0 seuil{c}',f'Rz{i} z{i} 0 100k'])
  if m=='H60':
   a.extend([f'Bdrv{i} d{i} 0 V=3.3*({int(not high)}*V(pin)+V(back))'])
  else:
   en='V(off)' if m=='local_EN' else '1'
   a.extend([f'Bdrv{i} d{i} 0 V={v-.1}*(1-V(z{i})*{en})'])
  a.extend([f'Rg{i} d{i} g{i} {(60,180)[c]}',f'Cg{i} g{i} 0 19p',f'Cm{i} g{i} r{i} 2.3p',
    f'M{i} r{i} g{i} 0 0 fet{c} W=1u L=1u',f'Rpu{i} v{i} r{i} {(1515,1485)[c]}',
    f'Ri{i} v{i} r{i} {(100000,10000)[c]}',f'Cr{i} r{i} 0 {x["ajout_pF"]+(153.1,43.1)[c]}p',
    f'Sgpio{i} r{i} 0 {"pin" if ph=="GPIO12" else "0"} 0 od',
    f'.save V(r{i}) V(g{i}) V(q{i})',
    f'.meas tran avant{i} FIND V(r{i}) AT=.99u',f'.meas tran pic{i} MAX V(r{i}) FROM 1u TO 3.99u',
    f'.meas tran creux{i} MIN V(r{i}) FROM 1u TO 3.99u',
    f'.meas tran bas{i} FIND V(r{i}) AT=3.99u',f'.meas tran apres{i} FIND V(r{i}) AT=4.9u'])
  if ph=='capture' and m in ('local','local_EN'):
   a.append(f'.meas tran chute{i} WHEN V(r{i})=.4 FALL=1')
 Path('localH109.cir').write_text('\n'.join(a+['.tran 0 5u 0 .5n','.end','']))
if __name__=='__main__':build()
