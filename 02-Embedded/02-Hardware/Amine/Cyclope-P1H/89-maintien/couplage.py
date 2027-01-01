"""Franchissements ESP et diaphonie sur voie immobile. V33 = 3,6 V."""
from pathlib import Path
import struct,csv,sys
h,b=(Path(sys.argv[1])/'reseauxH89.raw').read_bytes().split('Binary:\n'.encode('utf-16le'),1)
cols=[l.split()[1][2:-1].lower() for l in h.decode('utf-16le').splitlines() if l.startswith('\t')][1:]
assert len(cols)==len(set(cols))==66
raw=list(struct.iter_unpack('<d66f',b))
edges=[0]+[i for i in range(1,len(raw)) if abs(raw[i][0])<abs(raw[i-1][0])]+[len(raw)]
assert len(edges)==5
with open('couplage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('cas R_ohm Cm_pF motif ligne etat min_V max_V bruit_mV passages fin_ns alerte'.split())
 for k,(i,j) in enumerate(zip(edges,edges[1:])):
  t,*data=zip(*raw[i:j]);t=[abs(u)*1e9 for u in t]
  assert t[-1]>9.999 and max(y-x for x,y in zip(t,t[1:]))<.00501
  for n,v in zip(cols,data):
   state=('L' if v[0]<1 else 'H')+('L' if v[-1]<1 else 'H')
   static=state[0]==state[1]
   a,b=min(v),max(v)
   noise=max(abs(a-v[0]),abs(b-v[0])) if static else None
   times=[t[m]+(h-l)*(t[m+1]-t[m])/(r-l) for h in (.9,2.7) for m,(l,r) in enumerate(zip(v,v[1:])) if l<h<=r or l>h>=r]
   alert=a<-.3 or b>3.9 or len(times)!=(0 if static else 2)
   w.writerow([k,[20.9,23.1][k//2],[.1,.5][k%2],n[1],n[2:],state,round(a,6),round(b,6),round(1000*noise,3) if static else '',len(times),round(max(times)-2,5) if times else '',int(alert)])
