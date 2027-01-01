"""Contrôle hors ligne des 118 échantillons conservés du lot H175."""
import hashlib,csv
from pathlib import Path
assert hashlib.sha256(Path('Masse.cir').read_bytes()).hexdigest()=='1896728411fa4cf2fa5f0a27f6b1c07ebbd14e6ac4c0c87edf74fd5614a864e5'
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
obs=read('Traces.csv')
refs=read('Asymetrie.csv')
assert len(obs)==118 and len(refs)==6
t=[float(o['t_s']) for o in obs]
assert t[0]==0 and abs(t[-1]-2e-6)<1e-14 and all(i<j for i,j in zip(t,t[1:]))
d=[]
for o in obs:
 for r in refs:
  d.extend([abs(float(o['u'+r['Id']])-float(r['IO_V'])),abs(float(o['g'+r['Id']])-float(r['Delta_mV'])/1000)])
assert all(x<1e-7 for x in d)
print(len(d),'comparaisons',max(d)*1e9,'nV')
