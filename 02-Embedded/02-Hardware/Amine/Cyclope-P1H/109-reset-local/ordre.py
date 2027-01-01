"""Ordre logiciel et réarmement, chronologie volontairement comprimée."""
from itertools import product
from pathlib import Path
def cases():
 for j,(ordre,cap,scenario) in enumerate(product(('H60','anticipe'),(0,470,2200,4700),('normal','avant','apres','retour'))):
  yield dict(i=j,ordre=ordre,pF=cap,scenario=scenario)
def build():
 a=['* H109 RESETB/RUN. Time compressed. ARM2 at 3us. Fault from 3.2us to 6us.',
   '.options method=gear reltol=.0005','.model od SW(Ron=65 Roff=1G Vt=.5)',
   '.model seuil SW(Ron=1 Roff=1G Vt=1.225 Vh=.645)',
   '.model fet NMOS(Level=1 Vto=.95 Kp=.65 Rs=.25 Rd=.25 Is=1p)',
   'Vcc v 0 2.884','Vun un 0 1']
 for x in cases():
  i=x['i'];s=x['scenario']
  arm=0 if s=='avant' else 3.465
  rel=2 if x['ordre']=='anticipe' else 4
  pin=f'{rel}u 1 {rel+.002}u 0 20u 0 20.002u 1' if s=='normal' else f'{min(rel,3.2)}u 1 {min(rel,3.2)+.002}u 0'
  a.extend([f'Vpin{i} p{i} 0 PWL(0 1 {pin})',
   f'Vq{i} y{i} 0 PWL(0 0 3u 0 3.002u {arm} 6u {arm} 6.002u {3.465 if s in ("retour","normal") else 0})',
   f'Vctl{i} c{i} 0 PWL(0 1 3.2u 1 3.202u {int(s=="normal")} 6u {int(s=="normal")} 6.002u 1)',
   f'Sa{i} y{i} q{i} c{i} 0 od',f'Rq{i} q{i} 0 4747',f'Cq{i} q{i} 0 60p',
   f'Sq{i} un z{i} q{i} 0 seuil',f'Rz{i} z{i} 0 100k',
   f'Bdrv{i} d{i} 0 V=2.784*(1-V(z{i}))',f'Rg{i} d{i} g{i} 180',f'Cg{i} g{i} 0 19p',f'Cm{i} g{i} r{i} 2.3p',
   f'Vsens{i} r{i} m{i} 0',f'M{i} m{i} g{i} 0 0 fet W=10u L=10u',f'Rpu{i} v r{i} 1485',f'Ri{i} v r{i} 10000',
   f'Cr{i} r{i} 0 {x["pF"]+43.1}p',f'Sgpio{i} r{i} 0 p{i} 0 od',
   f'.save I(Vsens{i}) V(r{i}) V(q{i}) V(g{i})',f'.meas tran pic{i} MAX V(r{i}) FROM 3.2u TO 5.9u',
   f'.meas tran avant{i} MAX V(r{i}) FROM 0 TO 2.99u',
   f'.meas tran retour{i} FIND V(r{i}) AT=19.9u',
   f'.meas tran courant{i} MAX I(Vsens{i}) FROM 3.2u TO 5.9u'])
  if s=='normal':
   a.extend([f'.meas tran haut{i} WHEN V(r{i})=2.3072 RISE=1',f'.meas tran bas{i} WHEN V(r{i})=.4 FALL=1'])
 Path('phaseH109.cir').write_text('\n'.join(a+['.tran 0 23u 0 2n','.end','']))
if __name__=='__main__':build()
