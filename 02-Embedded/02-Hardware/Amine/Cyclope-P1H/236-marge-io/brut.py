"""Contrôle du fichier RAW achevé indépendamment du journal .meas."""
from pathlib import Path
import numpy as np
import sys,hashlib,csv,re
src=Path(sys.argv[1])
assert src.stem in ('CaptureJ','CaptureP')
sha=lambda c:hashlib.sha256(c).hexdigest()
c=Path(src.stem+'.cir').read_bytes()
assert c==src.with_suffix('.cir').read_bytes()
buf=src.read_bytes()
p=buf.index('Binary:\n'.encode('utf-16le'))+16
h=buf[:p].decode('utf-16le')
assert 'Flags: real double forward nocompression' in h
n=int(re.search(r'No. Variables:\s*(\d+)',h)[1])
q=int(re.search(r'No. Points:\s*(\d+)',h)[1])
v={k.lower():int(i) for i,k in re.findall(r'\t(\d+)\t[VI]\((\w+)\)',h)}
print(q,n,v,len(buf)-p-q*n*8)
assert n==15 and len(v)==14 and len(buf)==p+q*n*8
a=np.frombuffer(buf,dtype='<f8',offset=p,count=q*n).reshape(q,n)
t=a[:,0]*1e6
print(t[-1])
assert np.isfinite(a).all() and (np.diff(t)>0).all() and t[0]==0 and abs(t[-1]-35)<1e-8
with open('Decouplage.csv') as f:
 refs={r['Point']:float(r['V']) for r in csv.DictReader(f,delimiter=';') if r['SHA256_cir']==sha(c) and r['Fraction']=='1.0'}
rows=[]
def record(k,y,x,end=None,avg=False):
 if end is None:res=np.interp(x,t,y);at=x
 else:
  tt=np.r_[x,t[(t>x)&(t<end)],end];s=np.interp(tt,t,y)
  if avg:res=np.dot(np.diff(tt),(s[1:]+s[:-1])/2)/(end-x);at=''
  else:j=s.argmin();res=s[j];at=tt[j]
 ref=refs.get('moyenne' if k=='avgmodule' else k)
 err=(res-ref)*1e6 if ref is not None else ''
 rows.append([k,x,end,at,res,ref,err,q,t[-1],sha(c),rawsha])
 print(k,res,err)
rawsha=sha(buf)
module=a[:,v['ji']]-a[:,v['ret']]
for label,x,end in [('repos',4,None),('bref',5,7),('long',12,18),('plateau',34.9,None),('bas',0,35)]:
 record(label,module,x,end)
for u in ('u95','u96','u97','u109','u161'):record(u,a[:,v['o'+u]]-a[:,v['g'+u]],0,35)
for i in ('iau161','i95'):record(i,a[:,v[i]],30,35,True)
record('avgmodule',module,30,35,True)
assert len(rows)==len(re.findall(rb'^\.meas tran',c,re.M))==13
with open(src.stem+'-brut.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Point Debut_us Fin_us Instant_us Mesure_SI Modele_SI Ecart_micro Points Fin_RAW_us SHA256_cir SHA256_RAW'.split());w.writerows(rows)
assert all(abs(r[6])<5 for r in rows[:10]+rows[-1:])
