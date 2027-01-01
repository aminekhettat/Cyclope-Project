"""Extraction des seuls transitoires terminés, sans modifier la simulation."""
import struct,re,sys,csv
from pathlib import Path
src=Path(sys.argv[1])
buf=src.read_bytes()
p=buf.index('Binary:\n'.encode('utf-16le'))+16
h=buf[:p].decode('utf-16le')
assert 'real forward stepped' in h and 'Variables: 6' in h
assert [r[1] for l in h.splitlines() if (r:=l.split()) and r[0].isdigit()][:4]==['time','V(out)','I(L2)','I(L3)']
params=[dict(x.split('=') for x in line.split()) for line in re.findall(r'^\.step (.*)',src.with_suffix('.log').read_text(),re.M)]
runs=[];pts=[]
for t,v,i,j,*_ in struct.iter_unpack('<d5f',buf[p:p+(len(buf)-p)//28*28]):
 t=abs(t)
 if pts and t<pts[-1][0]:runs.append(pts);pts=[]
 pts.append((t,v,i,j))
if abs(pts[-1][0]-9e-6)<1e-14:runs.append(pts)
with open(src.stem+'.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('l2n l3n ceff trns vmin vmax front i2 i3'.split())
 for k,pts in enumerate(runs):
  assert pts[0][0]<1e-12 and abs(pts[-1][0]-9e-6)<1e-14
  t,v,i,j=zip(*pts)
  w.writerow([*params[k].values(),min(v),max(v),min(y for x,y,*_ in pts if 1e-6<=x<=1.65e-6),max(i),max(j)])
print(len(runs),'transitoires complets')
