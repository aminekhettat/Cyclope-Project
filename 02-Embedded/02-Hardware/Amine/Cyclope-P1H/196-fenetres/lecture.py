"""Contrôle d'un préfixe immuable de Front179.raw. Ne requiert pas de journal finalisé."""
from pathlib import Path
import csv,sys,hashlib
import numpy as np
p=Path(sys.argv[1])
c=Path('../179-diagonale/Front179.cir').read_bytes()
assert c==p.with_suffix('.cir').read_bytes()
def prefix():
 with p.open('rb') as f:
  head=f.read(4096)
  sep='Binary:\n'.encode('utf-16le')
  n=head.index(sep)+len(sep)
  s=head[:n].decode('utf-16le')
  assert 'Flags: real double forward nocompression' in s
  cols=[t.split()[1] for t in s.splitlines() if t.startswith('\t')]
  assert len(cols)==15 and cols[0]=='time'
  f.seek(n)
  buf=f.read(120*100000)
  data=np.frombuffer(buf[:len(buf)//120*120],dtype='<f8').reshape(-1,15)
  end=np.flatnonzero(data[:,0]>18e-6)
  if not len(end):raise SystemExit('Fenêtre de 18 µs incomplète')
  return cols,data[:end[0]+1]
keys,d=prefix()
again,second=prefix()
assert keys==again and np.array_equal(d,second) and np.isfinite(d).all()
t=d[:,0]
assert t[0]==0 and 0<np.diff(t).min() and np.diff(t).max()<.251e-9
v=d[:,keys.index('V(ji)')]-d[:,keys.index('V(ret)')]
with open('../184-fronts/RC-179-0.125-1.0.csv') as f:ref={r['Signal']:float(r['V']) for r in csv.DictReader(f,delimiter=';')}
results=[];samples=[]
for label,a,b in [('io_bref',5,7),('io_long',12,18)]:
 idx=np.flatnonzero((t>=a*1e-6)&(t<=b*1e-6))
 j=idx[np.argmin(v[idx])]
 assert v[j]<=min(np.interp([a*1e-6,b*1e-6],t,v))
 results.append([label,len(idx),t[j]*1e6,v[j],ref[label],1e6*(v[j]-ref[label]),1e6*(v[j]-2.705)])
 for k in range(j-8,j+9):
  samples.append([label,k,*d[k],v[k]])
print(len(d),t[-1],results)
def emit(name,cols,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(cols);w.writerows(rows)
emit('Minima','Signal Points t_us LTspice_V H184_V Delta_uV Garde_uV'.split(),results)
emit('Extraits',['Signal','Index',*keys,'IO_V'],samples)
emit('Empreintes',['Circuit_SHA256','Donnees_15_doubles_LE_SHA256','Nombre','Dernier_s'],[[hashlib.sha256(c).hexdigest(),hashlib.sha256(d.tobytes()).hexdigest(),len(t),t[-1]]])
assert max(abs(r[5]) for r in results)<2
