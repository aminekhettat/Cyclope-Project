"""Comparer les 120 formes à LTspice et les 80 situations de référence à H102."""
from balayage import *
from pathlib import Path
import re,csv
root=Path(sys.argv[1])
p='chargeH103'
assert (root/(p+'.cir')).read_bytes()==Path(p+'.cir').read_bytes()
t,v=read(root/(p+'.raw'),True)
log=Path(p+'.log').read_text()
assert 'Total elapsed time:' in log and 'failed' not in log.lower()
rows=[]
for j,r,l in cases():
 x,w=waveform(r,l,5.5,24,4)
 for n,y in w.items():
  a=v['g'+str(j) if n=='g' else n+'x'+str(j)]
  z=2.16*y+(0 if n=='g' else .27)
  if n in ('pclk','href','g'):
   key={'pclk':'p','href':'h','g':'gd'}[n]+str(j)
   meas=float(re.search('^'+key+r': [^=]+=(\S+)',log,re.M).group(1))
   assert abs(meas-(max(a) if n=='pclk' else min(a)))<.00001
  q=np.interp(t,x,z)-a
  rows.append(dict(cas=j,ligne=n,Vmin=min(a),Vmax=max(a),ecart_mV=1000*max(abs(q)),rms_mV=1000*np.sqrt(np.mean(q**2))))
save('ecarts',rows)
print('Écart maximal mV',max(q['ecart_mV'] for q in rows))
