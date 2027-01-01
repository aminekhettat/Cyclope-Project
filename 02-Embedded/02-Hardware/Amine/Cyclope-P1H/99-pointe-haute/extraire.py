"""Extraire le deuxième cycle complet après identification de la trace H97."""
from pathlib import Path
import math,csv,struct,sys,hashlib
raw=Path(sys.argv[1])
source=Path('../94-capture/gearH94.cir')
assert raw.with_suffix('.cir').read_bytes()==source.read_bytes()
assert raw.with_suffix('.log').read_text().split('.step ')[1].startswith('test=0\n')
assert '.step test=2' in raw.with_suffix('.log').read_text() and 'Total elapsed time:' in raw.with_suffix('.log').read_text()
lib=raw.with_name('TPS63802_TRANS.LIB')
assert hashlib.sha256(lib.read_bytes()).hexdigest()=='451d9f1371068a6100666a1a80d32989ecd7073823b96e9a96cc998e4f9eb7df'
h,b=raw.read_bytes().split('Binary:\n'.encode('utf-16le'))
names=[x.split()[1] for x in h.decode('utf-16le').splitlines() if x.startswith('\t')]
assert names==['time','V(en)','V(esp)','V(load)','V(out)','V(pg)','V(vin)','I(L1)','I(Vsys)','L1:flux']
groups=[[] for i in range(760)]
last=-1
start=None
for off in range(0,len(b)-43,44):
 t,*v=struct.unpack_from('<d9f',b,off)
 t=abs(t)*1e6
 if t<last:
  assert start is None and hashlib.sha256(b[:off]).hexdigest()==Path("../97-pointe/trace.txt").read_text().split()[-1]
  start=off
  groups=[[] for i in range(760)]
 assert all(math.isfinite(x) for x in v)
 groups[min(int(t),759)].append(v)
 last=t
assert abs(last-760)<.001 and all(groups),last
assert max(x[2] for g in groups for x in g)<.40001 and min(x[2] for g in groups[576:674] for x in g)>.39999
print('Durée us, points, empreinte SHA256 des enregistrements du cas 2',last,sum(map(len,groups)),hashlib.sha256(b[start:]).hexdigest())
with open('formes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['test','debut_us']+[x+'_'+s for x in names[1:9] for s in ('min','max')])
 for i,g in enumerate(groups):
  w.writerow([2,i,*[round(float(z),6) for series in list(zip(*g))[:8] for z in (min(series),max(series))]])
