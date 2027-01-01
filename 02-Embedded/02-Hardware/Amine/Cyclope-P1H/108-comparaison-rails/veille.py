"""Chronologie locale relative au premier front ARM, puis perte et retour V33."""
from pathlib import Path
import itertools
def cases():
 for i,(en,delay,etat) in enumerate(itertools.product(('GND','RUN_N'),(12,35,60),('normal','retard','perte','reprise'))):
  yield dict(i=i,EN=en,delai_us=delay,cas=etat)
def build():
 a=['* H108 PWDN and RESETB, us referenced to ARM1 at t=10us. No ARM2.',
 'Vio u 0 2.884','.options reltol=.0001']
 for x in cases():
  j=x['i'];mode=x['cas']
  on=10+(x['delai_us'] if x['EN']=='RUN_N' else 0)
  # RUN perdu ou maintenu pendant le transitoire, KILL absent dès 90 us sauf en fonctionnement normal.
  arm=(mode=='reprise')
  rec=142 if arm else 300
  dis=90 if mode=='perte' and x['EN']=='RUN_N' else 300
  k=300 if mode=='normal' else 90
  sel=91 if mode!='normal' else 300
  # à 140 us, retour des niveaux logiques. Reset du séquenceur sauf défaut de reprise.
  a.extend([f'Rpu{j} u p{j} 1485',f'Cp{j} p{j} 0 93p',
    f'Rp{j} p{j} 0 R=if(time<{on}u,1G,if(time<90u,70,if(time<{rec}u,1G,70)))',
    f'Rru{j} u r{j} 1485',f'Cr{j} r{j} 0 93p',
    f'Rk{j} r{j} 0 R=if(time<{k}u,3,if(time<{300 if arm else 140}u,1G,3))',
    f'Rg{j} r{j} 0 R=if(time<{on}u,1G,if(time<90u,70,1G))',
    f'Ra{j} r{j} 0 R=if(time<{sel}u,1G,if(time<{min(141,dis)}u,4.5,1G))',
    f'.save V(r{j}) V(p{j})',f'.meas tran pwd{j} WHEN V(p{j})=0.8 FALL=1',
    f'.meas tran deb{j} MAX V(r{j}) FROM 0 TO 89u',
    f'.meas tran pic{j} MAX V(r{j}) FROM 90u TO 92u',
    f'.meas tran repli{j} FIND V(r{j}) AT=120u',f'.meas tran reveil{j} FIND V(p{j}) AT=155u',
    f'.meas tran rst{j} FIND V(r{j}) AT=155u'])
 Path('veilleH108.cir').write_text('\n'.join(a+['.tran 0 160u 0 5n','.end','']))
if __name__=='__main__':build()
