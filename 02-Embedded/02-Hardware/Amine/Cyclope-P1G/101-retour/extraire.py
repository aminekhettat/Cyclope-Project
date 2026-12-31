"""Réduction verticale bornée aux instants enregistrés par LTspice."""
import numpy as np,csv,sys
from pathlib import Path
buf=Path(sys.argv[1]).read_bytes()
head,body=buf.split('Binary:\n'.encode('utf-16-le'),1)
assert '3\tV(local)' in head.decode('utf-16-le')
tab=np.frombuffer(body,dtype=[('t','<f8'),('v','<f4',(6,))])
t=abs(tab['t'])
rows=list(csv.DictReader(open('../100-rearmement/service100.csv'),delimiter=';'))
bounds=np.r_[0,np.flatnonzero(np.diff(t)<0)+1,len(t)]
assert len(bounds)==129
def reduce(t,v,a,b):
 e=abs(v[a:b+1]-np.interp(t[a:b+1],t[[a,b]],v[[a,b]]))
 if max(e)<.001:return [a]
 k=a+int(e.argmax())
 return reduce(t,v,a,k)+reduce(t,v,k,b)
with open('profils.inc','w') as f:
 n=0
 for i,r in enumerate(rows):
  if float(r['mode']) or float(r['pont'])!=100:continue
  j=slice(*bounds[i:i+2]);x=t[j];y=tab['v'][j,2].astype(float)
  assert abs(np.interp(.084,x,y)-float(r['tension']))<.002
  idx=reduce(x,y,0,len(x)-1)+[len(x)-1]
  key=int(float(r['persiste'])*8+float(r['bouton'])*4+float(r['coin'])*2+(float(r['alim'])>4))
  print(f'V{key} p{key} 0 PWL(',file=f)
  for k in idx:print(f'+ {x[k]:.12g} {y[k]:.9g}',file=f)
  print('+ )',file=f);n+=1
 assert n==16
