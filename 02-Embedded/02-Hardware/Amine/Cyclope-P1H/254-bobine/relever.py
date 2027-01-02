"""Conserver les pas LTspice utiles par tronçons clos avec un point de part et d'autre."""
from pathlib import Path
src=Path('../248-commutation/amorcage.py').read_text()
exec(src[:src.index('rows=[]')])
assert src.stem=='Direct'
print(q,t[-1])
for u,v in [(300,360),(360,390),(390,400),(400,410),(410,450),(450,500),(500,550),(550,600),(600,603),(603,625),(625,650),(650,700),(700,790),(790,799)]:
 if t[-1]<=v:break
 dest=Path(f'Trace-{u}-{v}.csv')
 lo,hi=np.searchsorted(t,[u,v])
 cols=['I(L1)','V(vin)','V(out)','V(radio)','V(pg)','I(Vsys)']
 assert lo>0 and hi<q
 if dest.exists():
  with dest.open() as f:
   reader=csv.reader(f,delimiter=';');header=next(reader);data=list(reader)
   assert len(data)==hi-lo+2 and data[0][-1]==hashlib.sha256(c).hexdigest()
   assert np.array_equal(np.array([float(r[0]) for r in data]),t[lo-1:hi+1])
   assert np.array_equal(np.array([float(r[1]) for r in data]),a['v'][lo-1:hi+1,indices['I(L1)']])
  continue
 with dest.open('x') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['us',*cols,'SHA256_initial'])
  for j in range(lo-1,hi+1):
   w.writerow([t[j],*[float(a['v'][j,indices[k]]) for k in cols],hashlib.sha256(c).hexdigest() if j==lo-1 else ''])
