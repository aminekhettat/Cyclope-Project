"""Lignes H85 avec une masse locale commune. Échelon de données sur le front descendant."""
from pathlib import Path
import re,itertools
base=Path('../65-interface-dvp/lignesH65.cir').read_text()
routes={n.lower():float(l) for n,l in re.findall(r'^T(\w+) .*\+([\d.]+)\*6p',base,re.M)}
assert len(routes)==11
def cases():
 for j,(r,l) in enumerate(itertools.product((35,65),(0,.2,1,2,5))):
  yield j,r,l
def build(filename,step):
 s=['* H102 shared residual return, FPC + reference PCB, 24 MHz pixel clock',
 '.options plotwinsize=0 reltol=.0001']
 for j,r,l in cases():
  g=f'g{j}'
  s.extend([f'Rg{j} gn{j} 0 0.04',f'Lg{j} {g} gn{j} {l}n' if l else f'Rz{j} {g} gn{j} 1u',f'.save V({g})'])
  for line,length in routes.items():
   node=f'{line}x{j}'
   src={'pclk':'PULSE(2.66 .14 2n 1n 1n 19.833333n 41.666667n)','href':'2.66','vsync':'.14'}.get(line,'PULSE(.14 2.66 2n 1n 1n 40.666667n 83.333333n)')
   s.extend([f'V{node} s{node} {g} {src}',f'R{node} s{node} t{node} {r}',
    f'T{node} t{node} 0 {node} 0 Z0=55 TD={126+length*6:.6f}p',f'C{node} {node} 0 10p',f'.save V({node})'])
  s.extend([f'.meas tran h{j} MIN V(hrefx{j})',f'.meas tran p{j} MAX V(pclkx{j})',f'.meas tran gd{j} MIN V(g{j})'])
 s.extend([f'.tran 0 82n 0 {step}p','.end',''])
 Path(filename+'.cir').write_text('\n'.join(s))
if __name__=='__main__':
 build('communH102',10)
 build('finH102',5)
