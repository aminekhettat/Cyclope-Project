"""Perte aval imposée, y compris défaut de liaison invisible de l'amont."""
from pathlib import Path
src=Path('../105-autorisation-video/pertesH105.cir').read_text()
def cases():
 for i,(tag,local,far) in enumerate([('chute',0,0),('partielle',1.33,1.33),('creux',1.41,1.41),('nappe',1.5,0),('alerte',1.27,1.27)]):
  for j,(pg,vt,tf,tu) in enumerate([(0,.90,7,165),(1,.86,10,178),(1,.93,1.5,135)]):
   yield dict(n=i*3+j,incident=tag,local=local,capteur=far,PG=pg,seuil=vt*1.5,retard=tf,reprise=tu)
def build():
 p=src[:src.index('.param target')].replace('S1 one ena en 0 input','S1 one ena clr 0 input').replace('unit run clk rst pwd v av en kill params: test=0 action=0','unit run clk rst clr pg params: test=0 rp106=10k')
 p=p.replace(src.splitlines()[0],'* H106 simulated downstream loss. PG represented by control PWL, nominal emitter off by default')
 p+="""
Vdd v 0 {vv}
Van av 0 {vv}
Ven en 0 PWL(0 0 .1u 0 .11u 3.3)
R106 en clr {rp106}
C106 clr 0 {cg}
S106 clr 0 pg 0 od
.model od SW(Ron=300 Roff=1T Vt=0.5)
Vgo go 0 PWL(0 0 1.5u 0 1.505u 3.3 2u 3.3 2.005u 0 2.7u 0 2.705u 3.3 214u 3.3 214.005u 0 215u 0 215.005u 3.3 216u 3.3 216.005u 0 217u 0 217.005u 3.3)
V12 g12 0 0
V13 g13 0 1
.ends unit
"""
 # PG is released initially to establish the running state, after the initial soft-start.
 for x in cases():
  j=x['n'];v=x['local'];f=x['capteur']
  det=x['PG'] and v<x['seuil']
  if det:
   lo=5+10*(1.5-x['seuil'])/(1.5-v)+x['retard']
   hi=22+10*(1.44-v)/(1.5-v)+x['reprise']
   pulse=f'PWL(0 0 {lo}u 0 {lo+.001}u 1 {hi}u 1 {hi+.001}u 0)'
  else:pulse='0'
  p+=f'Vpg{j} pg{j} 0 {pulse}\n'
  p+=f'Vdv{j} dv{j} 0 PWL(0 1.5 5u 1.5 15u {f} 22u {f} 32u 1.5)\n'
  p+=f'X{j} r{j} c{j} z{j} clr{j} pg{j} unit test={0 if j%3==2 else 1} rp106={10000 if x["PG"] else 1}\n'
  p+=f'.save V(r{j}) V(c{j}) V(z{j}) V(clr{j}) V(dv{j})\n'
  for tag,node,us in [('init','r',4),('creux','c',21),('bas','clr',25),('retour','c',213),('arm','r',213),('reset','z',213),('un','z',216),('deux','z',218)]:
   p+=f'.meas tran {tag}{j} FIND V({node}{j}) AT={us}u\n'
  if det:p+=f'.meas tran fin{j} WHEN V(c{j})=.54 FALL=1\n'
 Path('coeurH106.cir').write_text(p+'.tran 0 219u 0 40n\n.end\n')
if __name__=='__main__':build()
