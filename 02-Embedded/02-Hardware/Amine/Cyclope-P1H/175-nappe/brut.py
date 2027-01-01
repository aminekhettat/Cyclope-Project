"""Contrôler le dernier point effectivement écrit par LTspice sans exporter les chemins."""
import csv,struct,re,sys,hashlib
from pathlib import Path
src=Path(sys.argv[1])
assert src.with_suffix('.cir').read_bytes()==Path('Masse.cir').read_bytes()
raw=src.read_bytes()
pos=raw.index('Binary:\n'.encode('utf-16le'))+16
h=raw[:pos].decode('utf-16le')
assert 'Flags: real double forward' in h
n=int(re.search(r'No. Variables:\s*(\d+)',h)[1])
q=int(re.search(r'No. Points:\s*(\d+)',h)[1])
assert len(raw)-pos==n*q*8
keys={name:int(i) for i,name in re.findall(r'\t(\d+)\tV\(([ug]\d)\)',h)}
assert len(keys)==12
x=struct.unpack('<'+'d'*n,raw[-8*n:])
assert abs(x[0]-2e-6)<1e-14
out=[]
for r in csv.DictReader(open('Asymetrie.csv'),delimiter=';'):
 for p,k,s in [('u','IO_V',1),('g','Delta_mV',1000)]:
  v=x[keys[p+r['Id']]]
  expected=float(r[k])/s
  assert abs(v-expected)<1e-7
  out.append([r['Id'],p,x[0],expected,v,(v-expected)*1e9])
assert len(out)==12
with open('Brut.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Cas Noeud Instant_s Calcul_V LTspice_V Erreur_nV'.split())
 w.writerows(out)
print(q,'points',max(abs(y[-1]) for y in out),'nV',hashlib.sha256(src.with_suffix('.cir').read_bytes()).hexdigest())
with open('Traces.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['t_s',*keys])
 for row in struct.iter_unpack('<'+'d'*n,raw[pos:]):
  w.writerow([abs(row[0]),*[row[i] for i in keys.values()]])
