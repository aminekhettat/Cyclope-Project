"""Trois chemins de onze lignes, échelon et retour, topologie H65."""
from pathlib import Path
import re,csv
base=Path('../65-interface-dvp/lignesH65.cir').read_text()
routes=dict(re.findall(r'^T(\w+) .*\+([\d.]+)\*6p',base,re.M))
assert set(routes)==set('D0 D1 D2 D3 D4 D5 D6 D7 PCLK HREF VSYNC'.split())
net=['* H85 independent lines, camera 2.8 V to 3.3 V domain, 24 MHz PCLK','Vcam src 0 PULSE(0.14 2.66 2n 1n 1n 19.833333n 41.666667n)','Vbuf buf 0 PULSE(0.1 3.2 2n 1n 1n 19.833333n 41.666667n)']
for path in 'dab':
 for name,l in routes.items():
  n=path+name
  src,r,z,td,c=('buf',30,55,0,10) if path=='b' else ('src',35,55,126,10 if path=='d' else 5.5)
  net.extend([f'R{n} {src} t{n} {r}',f'T{n} t{n} 0 {n} 0 Z0={z} TD={td+float(l)*6:.6f}p',f'C{n} {n} 0 {c}p',f'.save V({n})'])
for rs in [0,22,33,47]:
 n=f'x{rs}'
 net.extend([f'Rx{rs} src t{n} {25+rs}',f'Tx{rs} t{n} 0 {n} 0 Z0=55 TD=226p',f'Cx{rs} {n} 0 15p',f'.save V({n})'])
net.extend(['.options plotwinsize=0','.tran 0 43n 0 10p','.end'])
Path('videoH85.cir').write_text('\n'.join(net)+'\n')
