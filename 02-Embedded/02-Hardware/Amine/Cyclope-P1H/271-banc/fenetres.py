"""Comparer les seules fenêtres closes du témoin et des essais en cours."""
from pathlib import Path
import csv,gzip,sys,re,hashlib
import numpy as np
def decode(n,raw,net):
 p=raw.index('Binary:\n'.encode('utf-16le'))+16
 h=raw[:p].decode('utf-16le')
 assert 'Flags: real forward' in h
 assert int(re.search(r'No. Variables:\s*(\d+)',h)[1])==11
 q=min(int(re.search(r'No. Points:\s*(\d+)',h)[1]),(len(raw)-p)//48)
 idx={k:int(i)-1 for i,k in re.findall(r'\t(\d+)\t([^\t]+)\t(?:voltage|device_current)',h)}
 a=np.frombuffer(raw,dtype=[('t','<f8'),('v','<f4',(10,))],offset=p,count=q)
 t=abs(a['t'])*1e6
 assert np.isfinite(t).all() and (np.diff(t)>0).all() and t[0]==0
 print(n,round(t[-1],4))
 return t,{k:a['v'][:,j].astype(float) for k,j in idx.items()},hashlib.sha256(net).hexdigest()
with open('../250-temoin-u3/Archive.csv') as f:r,=csv.DictReader(f,delimiter=';')
sha=r['SHA256_RAW']
b=gzip.decompress((Path.home()/'.cache/cyclope-validation/H250'/('Direct-'+sha+'.raw.gz')).read_bytes())
assert hashlib.sha256(b).hexdigest()==sha
data={'Direct':decode('Direct',b,Path('../250-temoin-u3/Direct.cir').read_bytes())}
for s in sys.argv[1:]:
 p=Path(s);n=p.stem
 assert n in ('RetourH227','DirectV1','DirectV2','DirectC22','RetourV1','RetourV2','RetourC22')
 net=Path('../256-regulation' if n.startswith('Direct') else '.',n+'.cir').read_bytes()
 assert net==p.with_suffix('.cir').read_bytes()
 data[n]=decode(n,p.read_bytes(),net)
rows=[]
for n,(t,y,sha) in data.items():
 for u,v in [(0,307),(307,310),(310,340),(340,360),(360,390),(390,410),(410,450),(450,500),(500,550),(550,600),(600,700.1),(700.1,799)]:
  if v>=t[-1]:break
  lo,hi=np.searchsorted(t,[u,v])
  for k in ('V(vin)','V(out)','V(radio)','V(pg)','I(L1)','I(Vsys)'):
   z=y[k] if k!='I(Vsys)' else -y[k]
   times=np.r_[u,t[lo:hi],v]
   sig=np.r_[np.interp(u,t,z),z[lo:hi],np.interp(v,t,z)]
   assert np.isfinite(sig).all()
   rows.append([n,u,v,'I_source' if k=='I(Vsys)' else k,sig.min(),sig.max(),times[sig.argmax()],sig[-1],sha])
with open('Fenetres.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas De_us A_us Signal Minimum Maximum Tpic_us Fin SHA256_CIR'.split());w.writerows(rows)
