"""Conserver les 24 cas à 400 mA terminés, indépendamment de la suite du calcul."""
from pathlib import Path
import struct,sys,re,csv
p=Path(sys.argv[1])
h,b=p.read_bytes().split('Binary:\n'.encode('utf-16le'))
names=[s.split()[1] for s in h.decode('utf-16le').splitlines() if s.startswith('\t')]
assert len(names)==15 and names[:4]==['time','V(esp)','V(load)','V(rail)']
steps=re.findall(r'^\.step cap=(\S+) tau=(\S+) choix=(\d+)',p.with_suffix('.log').read_text(),re.M)
waves=[]
for k in range(0,len(b)-63,64):
 t,v,i=struct.unpack_from('<dff',b,k)
 t=abs(t)*1e6
 if not waves or t<waves[-1][-1][0]:
  if len(waves)==24:break
  waves.append([])
 waves[-1].append((t,v,i))
assert len(waves)==24
out=[]
for x,(cap,tau,choice) in zip(waves,steps):
 assert int(choice)<2 and abs(x[-1][0]-240)<1e-6 and abs(max(i for t,v,i in x)-.4)<1e-6
 def subset(lo,hi):return [v for t,v,i in x if lo-1e-7<=t<=hi+1e-7]
 out.append(dict(cap=cap,tau=tau,choix=choice,points=len(x),minimum=min(subset(10,115)),
  maximum=max(subset(115,240)),avant=max(subset(1,10)),plateau=max(subset(20,115))))
with open('front400.csv','w') as f:
 w=csv.DictWriter(f,out[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(out)
