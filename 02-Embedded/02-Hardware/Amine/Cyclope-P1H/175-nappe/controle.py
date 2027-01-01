import re,hashlib
from pathlib import Path
from nappe import read
s=Path('Masse.txt').read_text()
assert s.splitlines()[0]==hashlib.sha256(Path('Masse.cir').read_bytes()).hexdigest()
res=[]
for r in read('Asymetrie.csv'):
 for key,champ,mult in [('io','IO_V',1),('gap','Delta_mV',1000)]:
  mesure=float(re.search(rf"^{key}_{r['Id']}: .*?=(\S+)",s,re.M)[1])
  res.append(abs(mesure-float(r[champ])/mult))
assert len(res)==12 and max(res)<1e-7
print('Erreur maximale en V',max(res))
