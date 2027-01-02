"""Maintenir la lecture du témoin jusqu’à la fermeture du dernier pas de 800 µs."""
from pathlib import Path
import sys,hashlib,time,gzip,struct,re,os
p=Path(sys.argv[1])
assert p.stem in ('RetourH227','RetourV1','RetourC22','RetourV2')
c=Path(p.stem+'.cir').read_bytes()
assert c==p.with_suffix('.cir').read_bytes()
with p.open('rb',buffering=0) as f:
 start=time.monotonic()
 while time.monotonic()-start<43200:
  f.seek(0)
  header=f.read(4096)
  pos=header.index('Binary:\n'.encode('utf-16le'))+16
  h=header[:pos].decode('utf-16le')
  n=int(re.search(r'No. Variables:\s*(\d+)',h)[1])
  q=int(re.search(r'No. Points:\s*(\d+)',h)[1])
  assert n==11 and 'Flags: real forward' in h
  size=os.fstat(f.fileno()).st_size
  if q and size==pos+48*q:
   f.seek(size-48)
   t=abs(struct.unpack('<d',f.read(8))[0])
   if abs(t-.0008)<1e-14:
    f.seek(0);b=f.read()
    time.sleep(2);f.seek(0)
    if f.read()==b:break
  time.sleep(2)
 else:raise TimeoutError
sha=hashlib.sha256(b).hexdigest()
dest=Path.home()/'.cache/cyclope-validation/H271'
dest.mkdir(exist_ok=True,parents=True)
out=dest/(p.stem+'-'+sha+'.raw.gz')
if not out.exists():
 with out.open('xb') as f:f.write(gzip.compress(b,compresslevel=2,mtime=0))
assert gzip.decompress(out.read_bytes())==b
Path(p.stem+'-archive.csv').write_text('Points;Fin_s;Octets;SHA256_RAW;SHA256_CIR\n'+f'{q};{t};{len(b)};{sha};{hashlib.sha256(c).hexdigest()}\n')
print(out,q,t)
