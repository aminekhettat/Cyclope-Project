"""Contrôle provisoire avant le premier échelon de charge, trace compressée."""
import re,sys,csv,hashlib
import numpy as np
from pathlib import Path
src=Path(sys.argv[1])
assert src.stem in ('U3H227','U3V1','U3V2','U3C22','Direct','Entree','Sortie')
c=Path('../250-temoin-u3' if src.stem in ('Direct','Entree','Sortie') else '.',src.stem+'.cir').read_bytes()
assert c==src.with_suffix('.cir').read_bytes()
buf=src.read_bytes()
p=buf.index('Binary:\n'.encode('utf-16le'))+16
h=buf[:p].decode('utf-16le')
assert 'Flags: real forward' in h
n=int(re.search(r'No. Variables:\s*(\d+)',h)[1])
q=int(re.search(r'No. Points:\s*(\d+)',h)[1])
q=min(q,(len(buf)-p)//(8+4*(n-1)))
indices={name:int(i)-1 for i,name in re.findall(r'\t(\d+)\t([^\t]+)\t(?:voltage|device_current)',h)}
assert n==11 and len(indices)==10,indices
a=np.frombuffer(buf,dtype=[('t','<f8'),('v','<f4',(n-1,))],offset=p,count=q)
t=abs(a['t'])*1e6
assert np.isfinite(t).all() and (np.diff(t)>0).all() and t[0]==0 and t[-1]>360
rows=[]
for x,y in [(310,320),(320,340),(340,360)]:
 mask=(t>=x)&(t<y)
 for name in ('V(out)','V(radio)','V(pg)','V(vin)','I(L1)'):
  v=a['v'][mask,indices[name]]
  assert np.isfinite(v).all()
  rows.append([src.stem,x,y,len(v),name,float(min(v)),float(max(v)),float(v[-1]),hashlib.sha256(c).hexdigest()])
  print(x,y,name,round(float(min(v)),5),round(float(max(v)),5),round(float(v[-1]),5))
pg=a['v'][:,indices['V(pg)']]
switch=np.flatnonzero((pg[:-1]<2)&(pg[1:]>=2)&(t[1:]<360))
print('PG',[(t[i],t[i+1]) for i in switch][:5])
with open(src.stem+'-rampe.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas De_us A_us Points Signal Minimum Maximum Dernier SHA256'.split());w.writerows(rows)
