"""Trois charges OE et RESETB, limites volontairement indépendantes des modèles numériques."""
from pathlib import Path
import itertools
def cases():
 for j,(drive,pull,c,ron,up) in enumerate(itertools.product(('RUN','Q2','RESETB'),(1485,1515),(40,150),(20,65),('bas','haut'))):
  yield dict(j=j,oe=drive,r=pull,c=c,ron=ron,coin=up)
def build():
 s=['* H105 active high OE vs actual camera reset, times compressed',
    '.options reltol=.0001 plotwinsize=0',
    'Vrun run 0 PWL(0 0 1u 0 1.005u 3.3 6u 3.3 6.005u 0)',
    'Vq q 0 PWL(0 0 2u 0 2.005u 3.3 6u 3.3 6.005u 0)',
    'Vreset reset 0 PWL(0 1 3u 1 3.001u 0 5u 0 5.001u 1)',
    '.model fast SW(Ron=20 Roff=1T Vt=.5)',
    '.model slow SW(Ron=65 Roff=1T Vt=.5)']
 for x in cases():
  j=x['j'];up=x['coin']=='haut';direct=x['oe']=='RESETB'
  v=2.884 if up else 2.7
  # Les fuites aux deux limites englobent les rappels internes du traducteur.
  leak=(-.3 if up else 6) if direct else 0
  ri=10000 if up else 100000
  oe=f'z{j}' if direct else f'b{j}'
  s += [f'V{j} v{j} 0 {v}',f'R{j} v{j} z{j} {x["r"]}',f'Ri{j} v{j} z{j} {ri}',
   f'C{j} z{j} 0 {x["c"]+(10.5 if direct else 0)}p',f'I{j} z{j} 0 {leak}u',
   f'S{j} z{j} 0 reset 0 {"fast" if x["ron"]==20 else "slow"}']
  if not direct:
   source='run' if x['oe']=='RUN' else 'q'
   s += [f'Rb{j} {source} {oe} {180 if up else 60}',f'Cb{j} {oe} 0 20.5p',
    f'Ib{j} {oe} 0 6u',f'Rd{j} {oe} 0 {"10k" if source=="run" else "1T"}']
  for key,node,th,edge in [('on',oe,1.08,'RISE'),('off',oe,.56,'FALL'),('rh',f'z{j}',.8*v,'RISE'),('rl',f'z{j}',.2*v,'FALL')]:
   s.append(f'.meas tran {key}{j} WHEN V({node})={th} {edge}=1')
  for key,node,at in [('low',f'z{j}',.9),('high',f'z{j}',4.9),('first',oe,1.9),('second',oe,2.9),('stop',oe,5.9)]:
   s.append(f'.meas tran {key}{j} FIND V({node}) AT={at}u')
 s+=['.tran 0 6.3u 0 2n','.end','']
 Path('oeH105.cir').write_text('\n'.join(s))
if __name__=='__main__':build()
