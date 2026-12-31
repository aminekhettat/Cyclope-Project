"""Contrôle à partir de la trace RAW non compressée, y compris pendant le balayage."""
from pathlib import Path
import numpy as np,re,sys,csv
from modele import axes,save
p=Path(sys.argv[1])/'masseH64'
h,b=p.with_suffix('.raw').read_bytes().split('Binary:\n'.encode('utf-16le'),1)
cols=[l.split()[1] for l in h.decode('utf-16le').splitlines() if l.startswith('\t')]
assert cols==['time','V(ag2)','V(av4)','V(d1)','V(dg15)','V(dv10)','V(i1)','V(io11)']
params=[dict(x.split('=') for x in s.split()) for s in re.findall(r'^\.step (.*)',p.with_suffix('.log').read_text(),re.M)]
data=np.frombuffer(b,dtype=[('t','<f8'),('v','<f4',(7,))],count=len(b)//36)
rows=[]
for j,block in enumerate(np.split(data,np.nonzero(np.diff(abs(data['t']))<0)[0]+1)):
 t=abs(block['t'])*1e6
 if not len(t) or t[-1]<11.99999:break
 ag,a,dc,dg,d,io,i=block['v'].astype(float).T
 out={k:float(params[j][k]) for k in axes}
 for k,v in zip('iad',(i-dg,a-ag,d-dg)):
  out[k+'min']=v.min()
  out[k+'max']=v.max()
  out[k+('ssv' if k=='a' else 'ss')]=np.interp(7,t,v)
 for k,v in zip(('gd','ga'),(dg,ag)):out[k]=np.interp(7,t,v)
 out.update(peakg=dg.max(),diff=np.abs(dg-ag).max())
 rows.append(out)
def key(x):return tuple(float(x[k]) for k in axes)
ref={key(x):x for x in csv.DictReader(open('mailles.csv'),delimiter=';')}
assert len(set(map(key,rows)))==len(rows)
print(len(rows),'cas complets')
print({k:round(max(abs(x[k]-float(ref[key(x)][k])) for x in rows)*1000,4) for k in rows[0] if k not in axes})
if len(rows)==len(ref):save('traces',rows)
