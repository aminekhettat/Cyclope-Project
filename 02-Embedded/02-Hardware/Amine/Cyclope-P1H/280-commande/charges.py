"""Comparer les charges traversant les deux broches de puissance du modèle."""
from generer import *
import re
p=Path('Reprise.cir');src=p.read_text()
assert hashlib.sha256(p.read_bytes()).hexdigest()==Path('Reprise.txt').read_text().splitlines()[0]
lines=['* H280 local charge accounting',*src.splitlines()[1:3],'.options method=gear reltol=.0001 numdgt=12 plotwinsize=0','.tran 0 125u 0 50n']
for j in (3,7):
 t=src[src.index(f'Ven{j} '):src.index(f'.meas tran m{j}_depart')]
 t=t.replace(f'Xreg{j} e{j} 0 i{j} o{j}',f'Vam{j} i{j} vin{j} 0\nVav{j} vout{j} o{j} 0\nXreg{j} e{j} 0 vin{j} vout{j}')
 lines.extend(t.splitlines())
 for n,expr in [('entree',f'I(Vam{j})'),('sortie',f'I(Vav{j})'),('dispo',f'-I(Vsrc{j})-I(Ci{j})-I(Bl{j})'),('recu',f'I(Co{j})+I(Cm{j})+I(Rl{j})')]:
  lines.append(f'.meas tran m{j}_{n} INTEG ({expr}) FROM=20u TO=120u')
 lines.extend([f'.meas tran m{j}_fin FIND V(z{j}) AT=120u',f'.meas tran m{j}_mini MIN V(i{j}) FROM=20u TO=120u'])
p=Path('Charge.cir');body='\n'.join(lines+['.end',''])
if p.exists():assert p.read_text()==body
else:p.write_text(body)
if Path('Charge.txt').exists():
 log=Path('Charge.txt').read_text()
 assert log.splitlines()[0]==hashlib.sha256(p.read_bytes()).hexdigest()
 d={(j,k):float(s.split('=')[-1].split()[0]) for j,k,s in re.findall(r'^m(\d+)_(\w+): (.*)$',log,re.M)}
 assert len(d)==12
 rows=[]
 for j in ('3','7'):
  a,b,x,y=[d[j,k]*1.e6 for k in ('entree','sortie','dispo','recu')]
  assert max(abs(a-x),abs(b-y))<.001
  rows.append([j,a,b,x,y,(b-a)*1000,(b/a-1)*100,d[j,'fin'],d[j,'mini']])
 save('Transfert','Cas Qin_uC Qout_uC Qamont_uC Qaval_uC Ecart_nC Ecart_pct DVfin_V VINmin_V',rows)
