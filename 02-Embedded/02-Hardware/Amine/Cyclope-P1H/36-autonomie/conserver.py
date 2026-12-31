"""Conserver uniquement les données des trois séquences initiales abouties."""
from pathlib import Path
import numpy as np,sys,hashlib
buf=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(buf).hexdigest()==Path('empreinte.txt').read_text().strip()
n=buf.index('Binary:\n'.encode('utf-16le'))+16
a=np.frombuffer(buf,dtype=[('t','<f8'),('v','<f4',(9,))],count=(len(buf)-n)//44,offset=n)
cuts=np.where(np.diff(abs(a['t']))<-.0001)[0]+1
assert len(cuts)==3
for j in cuts:assert abs(a['t'][j-1])>=759.99e-6
b=a[:cuts[-1]]
t=abs(b['t'])*1e6
keep=(t>=569.95)&(t<=675.05)
c=b[keep].copy()
np.savez_compressed('initial.npz',t=c['t'],v=c['v'][:,[1,4,5,7]])
