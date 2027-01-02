"""Banc court sur la première commutation. Conserver le pas maximal des fichiers H250."""
from pathlib import Path
for name in ['Entree','Sortie']:
 p=Path('../250-temoin-u3',name+'.cir')
 src=p.read_text()
 assert src.count('.tran 0 800u 0 25n')==1
 a=src.index('.meas tran')
 circuit=src[:a].replace('.tran 0 800u 0 25n','.tran 0 312u 0 25n')
 assert circuit.replace('312u','800u')==src[:a]
 measures=[]
 for node,key in [('V(vin)','vin'),('V(out)','out'),('V(radio)','radio'),('I(L1)','il')]:
  for op in ('MIN','MAX'):
   measures.append(f'.meas tran {key}_{op.lower()} {op} {node} FROM 307u TO 310u')
  measures.append(f'.meas tran {key}_fin FIND {node} AT 311.9u')
 Path('T'+name+'.cir').write_text(circuit+'\n'.join(measures)+'\n.end\n')
