"""Tester l'impédance de source, sans présumer la résistance associée à 302Ch."""
from pathlib import Path
import re
s=Path('avchH89.cir').read_text().splitlines()
out=['* H86 drive sweep. All 11 A pins, no PCB series resistor.']
for k,r in enumerate([20,35,47,65,85]):
 for line in s:
  if line.startswith('Va2 '):out.append(line.replace('Va2 ',f'Va{k} ').replace('sa2',f'sa{k}'))
  if re.match(r'^(Bh|Rs|T|Cp|L|R|C|\.save V\()a2',line):
   t=line.replace('a2',f'a{k}')
   if t.startswith('Rs'):t=t.rsplit(' ',1)[0]+' '+str(r)
   out.append(t)
out+=s[-3:]
assert sum(x.startswith('.save') for x in out)==55
Path('driveH89.cir').write_text('\n'.join(out)+'\n')
