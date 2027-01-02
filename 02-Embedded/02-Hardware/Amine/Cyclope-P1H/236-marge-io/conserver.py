"""Archive de calcul hors Git avec relecture intégrale et empreinte contrôlée."""
from pathlib import Path
import sys,hashlib,gzip,csv
p=Path(sys.argv[1])
assert p.stem in ('CaptureJ','CaptureP')
with open(p.stem+'-brut.csv') as f:rows=list(csv.DictReader(f,delimiter=';'))
b=p.read_bytes()
sha=hashlib.sha256(b).hexdigest()
assert len(rows)==13 and all(r['SHA256_RAW']==sha and r['Fin_RAW_us']=='35.0' for r in rows)
dest=Path.home()/'.cache/cyclope-validation/H236'
dest.mkdir(exist_ok=True,parents=True)
out=dest/(p.stem+'-'+sha+'.raw.gz')
if not out.exists():
 with out.open('xb') as f:f.write(gzip.compress(b,compresslevel=2,mtime=0))
assert gzip.decompress(out.read_bytes())==b
print(out,out.stat().st_size)
