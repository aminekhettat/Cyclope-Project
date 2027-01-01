"""Comparer 120 formes sur la fenêtre de 82 ns à LTspice."""
from synchro import *
from pathlib import Path
import re,csv
root=Path(sys.argv[1])
p='rebondH114'
assert (root/(p+'.cir')).read_bytes()==Path(p+'.cir').read_bytes()
t,v=read(root/(p+'.raw'),True)
log=Path(p+'.log').read_text()
assert 'Total elapsed time:' in log and 'failed' not in log.lower()
rows=[]
for j,r,l in cases():
 x,w=waveform(r,l,5.5,10,1,.5,0)
 for n,y in w.items():
  a=v['g'+str(j) if n=='g' else n+'x'+str(j)]
  z=2.52*y+(0 if n=='g' else .14)
  if n in ('pclk','href','g'):
   key={'pclk':'p','href':'h','g':'gd'}[n]+str(j)
   meas=float(re.search('^'+key+r': [^=]+=(\S+)',log,re.M).group(1))
   assert abs(meas-(max(a) if n=='pclk' else min(a)))<.00001
  q=np.interp(t,x,z)-a
  rows.append(dict(cas=j,ligne=n,Vmin=min(a),Vmax=max(a),ecart_mV=1000*max(abs(q)),rms_mV=1000*np.sqrt(np.mean(q**2))))
save('rebond',rows)
print('Écart maximal mV',max(q['ecart_mV'] for q in rows))
for j,r,l in cases():
 for low,high in [(.56,1.08),(.97,1.56),(.89,1.48),(1.5,1.92),(.56,1.92)]:
  q=v['pclkx'+str(j)]
  edges=t[schmitt(q,low,high)]
  if len(edges)!=1:print(j,r,l,low,high,edges)
q=v['pclkx4']
i=np.flatnonzero(q<=.56)[0]
mask=(t>=t[i])&(t<50)
print('Crête après passage bas (V)',float(q[mask].max()))
