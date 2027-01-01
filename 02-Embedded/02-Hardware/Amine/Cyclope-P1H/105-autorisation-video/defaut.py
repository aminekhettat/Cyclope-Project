"""Chute isolée avec ou sans intervention de GPIO12 sur RESETB."""
from pathlib import Path
src=Path('../96-inhibition/ensembleH96.cir').read_text()
s=src[:src.index('.ends unit')].replace('H96 simultaneous supply losses and additional intermediate level','H105 RESETB as OE. Latched GPIO12 command at 7us for a fault starting at 5us.')
s=s.replace('test=0\n','test=0 action=0\n').replace('modified=if(test>=6,1,0)','modified=0')
s=s.replace('Cr rst 0 {cp}','Cr rst 0 {cp+10.5p}\nRoe rst 0 1.666667Meg')
s=s.replace('V12 g12 0 0','V12 g12 0 PWL(0 0 7u 0 7.001u {action})')
s+=' .ends unit\n'
for i,n in enumerate([0,1,2,3,4,5,12,13,14,15,18,19]):
 for action in (0,1):
  j=2*i+action
  s+=f'X{j} r{j} c{j} z{j} p{j} v{j} a{j} e{j} k{j} unit test={n} action={action}\n'
  for tag,node,us in [('init','z',4),('rst','z',20),('run','r',20),('retour','z',33),('clock','c',33),('arm','r',33),('apres','z',38)]:
   s+=f'.meas tran {tag}{j} FIND V({node}{j}) AT={us}u\n'
  s+=f'.save V(r{j}) V(z{j}) V(c{j})\n'
s+='.tran 0 39u 0 10n\n.end\n'
Path('pertesH105.cir').write_text(s)
