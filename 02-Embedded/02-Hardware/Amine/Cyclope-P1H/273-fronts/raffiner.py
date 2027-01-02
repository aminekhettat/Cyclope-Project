"""Conserver les deux circuits les plus sensibles, même durée et pas maximal divisé par quatre."""
from pathlib import Path
lines=[];take=False
for line in Path('BancR.cir').read_text().splitlines():
 if line.startswith('Vs'):take=line.split()[0] in ('Vs4','Vs8')
 if take or line.startswith(('*','.options','.tran','.end')):lines.append(line.replace('402n 0 10p','402n 0 2.5p'))
assert sum(l.startswith('.meas') for l in lines)==4
p=Path('Fin.cir');text='\n'.join(lines)+'\n'
if p.exists():assert p.read_text()==text
else:p.write_text(text)
