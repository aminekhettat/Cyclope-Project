"""Lecture seule de l'avancement des analyses transitoires LTspice déjà lancées."""
import re,sys,struct
from pathlib import Path
for arg in sys.argv[1:]:
 p=Path(arg)
 assert p.stem in ('RetourH227','RetourV1','RetourC22','RetourV2','DirectV1','DirectV2','DirectC22')
 ref=Path('../256-regulation' if p.stem.startswith('Direct') else '.',p.stem+'.cir')
 assert ref.read_bytes()==p.with_suffix('.cir').read_bytes()
 with p.open('rb') as f:
  h=f.read(4096);offset=h.index('Binary:\n'.encode('utf-16le'))+16
  head=h[:offset].decode('utf-16le')
  n=int(re.search(r'No. Variables:\s*(\d+)',head)[1])
  q=int(re.search(r'No. Points:\s*(\d+)',head)[1])
  assert 'forward' in head
  stride=8+(n-1)*(8 if 'double' in head else 4)
  q=min(q,(p.stat().st_size-offset)//stride)
  if q<1:print(p.stem,'initialisation');continue
  f.seek(offset+(q-1)*stride)
  t=abs(struct.unpack('<d',f.read(8))[0])
  print(p.stem,q,round(t*1e6,5),'us')
