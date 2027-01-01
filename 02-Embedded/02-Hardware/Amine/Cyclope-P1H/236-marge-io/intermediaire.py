"""Extraire uniquement des fenêtres déjà closes, en lecture seule."""
from pathlib import Path
import csv,sys,re,hashlib
import numpy as np
src=Path(sys.argv[1])
assert src.stem in ('CaptureJ','CaptureP')
c=Path(src.stem+'.cir').read_bytes()
assert c==src.with_suffix('.cir').read_bytes()
buf=src.read_bytes()
p=buf.index('Binary:\n'.encode('utf-16le'))+16
h=buf[:p].decode('utf-16le')
assert 'Flags: real double forward nocompression' in h
n=int(re.search(r'No. Variables:\s*(\d+)',h)[1])
q=int(re.search(r'No. Points:\s*(\d+)',h)[1])
q=min(q,(len(buf)-p)//(8*n))
v={k:int(i) for i,k in re.findall(r'\t(\d+)\tV\((\w+)\)',h)}
assert n==15 and len(v)==12
a=np.frombuffer(buf,dtype='<f8',offset=p,count=q*n).reshape(q,n)
t=a[:,0]*1e6
assert np.isfinite(a).all() and (np.diff(t)>0).all() and t[0]==0
print(q,t[-1])
rows=[]
for nom,x,y in [('repos',3,5),('bref',5,7),('long',12,18),('maintien',30,34.9)]:
 if t[-1]<=y:break
 lo,hi=np.searchsorted(t,[x,y])
 assert np.diff(t[lo-1:hi+1]).max()<.000126
 for u,g in [('ji','ret')]+[('ou'+s,'gu'+s) for s in ('95','96','97','109','161')]:
  s=a[lo:hi,v[u]]-a[lo:hi,v[g]]
  rows.append([nom,x,y,hi-lo,u,g,t[lo+s.argmin()],s.min(),(s.min()-2.705)*1e6,hashlib.sha256(c).hexdigest()])
  if u=='ji':print(rows[-1][:-1])
if rows:
 with open(src.stem+'-partiel.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow('Phase Debut_us Fin_exclue_us Points Plus Moins Instant_us Min_V Garde_uV SHA256_cir'.split())
  w.writerows(rows)
