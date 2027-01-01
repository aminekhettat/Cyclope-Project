"""Comparer le franchissement interpolé de RUN à la fenêtre d'alimentation locale."""
import csv,struct,sys
from pathlib import Path
h,b=Path(sys.argv[1]).read_bytes().split('Binary:\n'.encode('utf-16le'))
cols=[s.split()[1] for s in h.decode('utf-16le').splitlines() if s.startswith('\t')]
assert len(cols)==177
data=list(struct.iter_unpack('<d176f',b))
assert abs(data[-1][0])>=38.99e-6
def cross(node,level):
 j=cols.index(f'V({node})')
 for x,y in zip(data,data[1:]):
  t=abs(x[0])*1e6
  if 4.5<t<20 and x[j]>level>=y[j]:
   return t+(abs(y[0])*1e6-t)*(x[j]-level)/(x[j]-y[j])
 raise ValueError(node)
with open('reprise.csv') as f:tests=list(csv.DictReader(f,delimiter=';'))
with open('temps.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('cas rail t_limite_us t_RUN_us retard_us theorique_us erreur_ns'.split())
 for x in tests:
  if not x['retard_vs_limite_us']:continue
  i=x['cas']
  io=x['rail']=='IO'
  t0=cross(('v' if io else 'av')+i,2.7 if io else 2.6)
  stop=cross('run'+i,1.65)
  theo=float(x['retard_vs_limite_us'])
  err=abs(stop-t0-theo)*1000
  assert err<20,(i,err)
  w.writerow([i,x['rail'],*[round(v,5) for v in (t0,stop,stop-t0,theo,err)]])
