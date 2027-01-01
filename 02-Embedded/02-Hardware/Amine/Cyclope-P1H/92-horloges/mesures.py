"""Extraction de dix impulsions complètes, horloge au récepteur."""
from pathlib import Path
import struct,csv,sys,re
h,b=(Path(sys.argv[1])/'clkH92.raw').read_bytes().split('Binary:\n'.encode('utf-16le'),1)
cols=[l.split()[1][2:-1].lower() for l in h.decode('utf-16le').splitlines() if l.startswith('\t')][1:]
assert len(cols)==len(set(cols))==45
t,*data=zip(*struct.iter_unpack('<d45f',b))
t=[abs(x)*1e9 for x in t]
assert t[-1]>639.99 and max(y-x for x,y in zip(t,t[1:]))<.02501
def cross(v,h,up):
 return [t[i]+(h-a)*(t[i+1]-t[i])/(b-a) for i,(a,b) in enumerate(zip(v,v[1:])) if (a<h<=b if up else a>h>=b)]
with open('fronts.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('profil charge_pF R_ohm Vmin Vmax freq_MHz Tmin_ns Tmax_ns pp_ns tr_ns tf_ns multiple'.split())
 for label,y in zip(cols,data):
  mode,c,r=re.fullmatch(r'(ref|ent|frac|exact|lent)c(\d+)r(\d+)',label).groups()
  a,m,z=[cross(y,x,True) for x in (.28,1.4,2.52)]
  b,n,q=[cross(y,x,False) for x in (2.52,1.4,.28)]
  multi=any(len(v)!=10 for v in [a,m,z,b,n,q])
  assert len(m)==len(n)==10
  periods=[j-i for i,j in zip(m,m[1:])]
  w.writerow([mode,c,r,*[round(x,5) for x in (min(y),max(y),9000/(m[-1]-m[0]),min(periods),max(periods),max(periods)-min(periods))],
      round(max(j-i for i,j in zip(a,z)),5) if not multi else '',round(max(j-i for i,j in zip(b,q)),5) if not multi else '',int(multi)])
