"""Croisement des deux diviseurs puis coupure retardée par rapport au franchissement."""
import itertools,math
from pathlib import Path
def cases():
 for i,(rc,vd,err,delay,mode) in enumerate(itertools.product(((1,16),(6,44),(33,44)),(.15,.30),(-.015,.015),(.26,1,2),('seuil','100mV'))):
  yield dict(i=i,R=rc[0],C=rc[1],Vd=vd,erreur=err,delai_us=delay,declenchement=mode)
def build():
 a=['* H108 DOVDD held. Delayed disconnect at raw threshold or after extra 100mV input differential',
 '.options reltol=.0001']
 for x in cases():
  j=x['i'];tau=x['C']*x['R'];eps=x['erreur'];extra=.1 if x['declenchement']=='100mV' else 0
  ka,kb=(.5005,.4995) if eps>0 else (.4995,.5005)
  th=(2.884*kb-eps-extra)/ka
  tc=tau*math.log(3.3/th)+x['delai_us']+.350+.05
  n=f'v{j}'
  a.extend([f'C{j} {n} 0 {x["C"]}u IC=3.3',f'R{j} {n} 0 {x["R"]}',
    f'V{j} a{j} 0 PWL(0 1 {tc}u 1 {tc+.001}u 0)',
    f'B{j} q{j} 0 V=4*max(0,(2.884-V({n})-{x["Vd"]})/1554.5)*V(a{j})',
    f'G{j} 0 {n} q{j} 0 1',f'.save V({n}) V(q{j}) V(a{j})',f'.meas tran pic{j} MAX V(q{j})',
    f'.meas tran charge{j} INTEG V(q{j})',f'.meas tran coupure{j} WHEN V(a{j})=.5 FALL=1',
    f'.meas tran tension{j} FIND V({n}) WHEN V(a{j})=.5 FALL=1'])
 Path('perteH108.cir').write_text('\n'.join(a+['.tran 0 700u 0 .025u uic','.end','']))
if __name__=='__main__':build()
