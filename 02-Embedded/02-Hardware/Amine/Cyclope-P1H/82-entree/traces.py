"""Relecture des pas complets en double précision, y compris pendant le calcul."""
import numpy as np,csv,sys,re
from pathlib import Path
src=Path(sys.argv[1])/'cableH82'
p=src.with_suffix('.raw')
with p.open('rb') as f:
 h=f.read(1600).decode('utf-16le',errors='ignore').split('Binary:\n')[0]
 assert 'double forward nocompression stepped' in h
 assert [x.split()[1] for x in h.split('Variables:\n')[-1].splitlines()][:8]==['time','V(c)','V(ov)','V(uv)','V(vin)','I(Btv)','I(Lcab)','I(Lesl)']
 start=len((h+'Binary:\n').encode('utf-16le'))
a=np.memmap(p,offset=start,mode='r',dtype='<f8',shape=((p.stat().st_size-start)//80,10))
t=np.abs(a[:,0])
idx=np.r_[0,np.flatnonzero(np.diff(t)<0)+1,len(t)]
steps=[dict((k,float(v)) for k,v in re.findall(r'(\w+)=(\S+)',s)) for s in src.with_suffix('.log').read_text().splitlines() if s.startswith('.step ')]
rows=[]
for step,i,j in zip(steps,idx,idx[1:]):
 if t[j-1]<63.99999e-6:break
 ts=t[i:j];c,ov,en,v,tvs,amp,il=a[i:j,1:8].T
 dt=np.diff(ts)
 assert np.all(dt>0) and ts[0]<1e-12
 slope=np.diff(v)/dt*1e-6
 def integ(x):return np.sum((x[:-1]+x[1:])*.5*dt)
 rows.append(dict(**step,peak=max(v),low=min(v[ts>=32e-6]),cap=max(c),en=max(en),over=max(ov),up=max(slope),down=min(slope),amp=max(amp),tvs=max(tvs),heat=integ(il**2)*step['damp'],fin=np.interp(31e-6,ts,v),neg=min(v),pulse_J=integ(tvs*v),Q_C=integ(np.maximum(amp,0)*(ts<31e-6)),maxstep=max(dt)))
print(len(rows),len(steps))
with open(sys.argv[2],'w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
