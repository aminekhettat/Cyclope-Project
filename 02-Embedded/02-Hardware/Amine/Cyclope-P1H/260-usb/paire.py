"""Contrôle LTspice 100 MHz des deux orientations en mode différentiel."""
from pathlib import Path
import itertools,hashlib
exec(Path('modes.py').read_text().split('def matrix')[0])
src=['* H260 H227 V1 V2 - USB modal conversion 100 MHz, axes de pistes','.ac lin 3 99Meg 101Meg']
cases=[]
for num,(pr,side,filt) in enumerate(itertools.product(('continu','discontinu'),'AB',('initial','self'))):
 prefix='c'+str(num)+'x'
 def node(i):return prefix+str(i)
 for k,(i,j,typ,d,out) in enumerate(edges):
  if typ=='R':continue
  label=prefix+str(k);a=node(i);b=node(j)
  if typ=='via':
   src.append(f'L{label} {a} {b} {d*.8}n Rser=.003')
   for u,v in enumerate([a,b]):src.append(f'Cv{label}x{u} {v} 0 {(.25+.1*(1-d))/2}p')
  else:
   z=45 if pr=='continu' else 45+30*out/d
   src.append(f'T{label} {a} 0 {b} 0 Z0={z} Td={6*d}p')
 for k in range(2):
  tag=prefix+str(k)
  a=node(W[k]);b=node(R2[k]);c=node(R1[k])
  src.extend([f'V{tag} s{tag} 0 AC .5 {k*180}',f'Rs{tag} s{tag} {a} 23'])
  if filt=='initial':src.append(f'Rp{tag} {b} {c} 22')
  else:src.extend([f'Rp{tag} {b} l{tag} 22',f'Lf{tag} l{tag} {c} 55n Rser=.2',f'Cf{tag} l{tag} {c} .5p'])
  p=node(pins[f'D{k+1}.1'])
  src.extend([f'Ld{tag} {p} z{tag} 1n Rser=0',f'Cd{tag} z{tag} 0 .42p'])
 if filt=='self':src.append(f'K{prefix} Lf{prefix}0 Lf{prefix}1 {45/55}')
 for k,p in enumerate(idx('J1.A6','J1.A7','J1.B6','J1.B7')):src.append(f'Cj{prefix}{k} {node(p)} 0 .5p')
 a,b=map(node,idx('J1.'+side+'6','J1.'+side+'7'))
 src.extend([f'Rj{prefix}p {a} 0 45',f'Rj{prefix}m {b} 0 45',f'B{num} sum{num} 0 V=V({a})+V({b})',f'.meas AC dif{num} FIND mag(V({a},{b})) AT=100Meg',f'.meas AC somme{num} FIND mag(V(sum{num})) AT=100Meg'])
 cases.append([num,pr,side,filt])
data=('\n'.join(src+['.end'])+'\n').encode()
p=Path('Paire.cir')
if p.exists():assert p.read_bytes()==data
else:p.write_bytes(data)
save('Cas','Index Profil Sens Etat',cases)
