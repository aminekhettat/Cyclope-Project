"""Tester la charge résiduelle du filtre juste après un ordre de reset."""
from itertools import product
from pathlib import Path
def cases():
 for j,(r,delta,c) in enumerate(product((47,100,150,220),(.02,.1,.5,1,3,10),(0,1))):
  yield dict(i=j,R=r,maintien_us=delta,coin=c)
def build():
 a=['* H109 RESETB after OD assertion and sudden release, NAND reassertion after 530ns',
    '.options method=gear reltol=.0005','Vcc v 0 2.884']
 for c in (0,1):
  a.extend([f'.model pin{c} SW(Ron={(20,65)[c]} Roff=1G Vt=.5)',
    f'.model fet{c} NMOS(Level=1 Vto={(.45,.95)[c]} Kp={(1.2,.65)[c]} Rs=.25 Rd=.25 Is=1p)'])
 for x in cases():
  j=x['i'];c=x['coin'];t=x['maintien_us']+1
  a.extend([f'Vpin{j} p{j} 0 PWL(0 0 1u 0 1.002u 1 {t}u 1 {t+.002}u 0)',
   f'Vdrv{j} d{j} 0 PWL(0 0 {t+.530}u 0 {t+.532}u 2.784)',
   f'Rg{j} d{j} g{j} {(60,180)[c]}',f'Cg{j} g{j} 0 19p',f'Cm{j} g{j} r{j} 2.3p',
   f'M{j} r{j} g{j} 0 0 fet{c} W=100u L=100u',f'Rpu{j} v r{j} 1485',f'Ri{j} v r{j} 10000',
   f'Cr{j} r{j} 0 53.6p',f'Sgpio{j} r{j} 0 p{j} 0 pin{c}',
   f'Rf{j} r{j} f{j} {x["R"]*(.99 if not c else 1.01)}',f'Cf{j} f{j} 0 {(4465,4935)[c]}p',
   f'.save V(r{j}) I(Rf{j})',f'.meas tran pic{j} MAX V(r{j}) FROM {t}u TO {t+.6}u',
   f'.meas tran avant{j} FIND V(r{j}) AT={t-.001}u',
   f'.meas tran imax{j} MIN I(Rf{j}) FROM 1u TO 12u',f'.meas tran fin{j} FIND V(r{j}) AT=12u'])
 Path('filtreH109.cir').write_text('\n'.join(a+['.tran 0 12.1u 0 1n','.end','']))
if __name__=='__main__':build()
