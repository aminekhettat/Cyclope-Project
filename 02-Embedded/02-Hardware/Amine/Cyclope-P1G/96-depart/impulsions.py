"""Intégrer les franchissements de EN par interpolation linéaire du fichier brut LTspice."""
import numpy as np,sys,csv
from pathlib import Path
buf=Path(sys.argv[1]).read_bytes()
for enc in ['utf-16-le','ascii']:
 hdr,mark,data=buf.partition('Binary:\n'.encode(enc))
 if mark:break
assert mark and '\t1\tV(en)\t' in hdr.decode(enc) and 'No. Variables: 9' in hdr.decode(enc)
a=np.frombuffer(data,dtype=[('time','<f8'),('v','<f4',8)])
t=abs(a['time'])
slices=np.r_[0,np.where(np.diff(t)<0)[0]+1,len(t)]
rows=list(csv.DictReader(open('front.csv'),delimiter=';'))
assert len(slices)==len(rows)+1
with open('impulsions.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['cas','ajout_ohm','rampe_s','minimum_V','instant_min_us','sous_1V2_ns','sous_0V4_ns'])
 for j,(u,v,x) in enumerate(zip(slices,slices[1:],rows),1):
  z=a['v'][u:v,0].astype(float);ts=t[u:v]
  assert abs(z.min()-float(x['mini']))<.0001 and abs(ts[-1]-.000265)<50e-9 and z[-1]>1.2
  def duration(level):
   y=z-level
   intervals=np.diff(ts)
   cross=(y[:-1]<0)!=(y[1:]<0)
   frac=np.minimum(y[:-1],y[1:])[cross]/(-abs(np.diff(y)[cross]))
   return round(1e9*(intervals[np.maximum(y[:-1],y[1:])<0].sum()+intervals[cross]@frac),3)
  w.writerow([j,x['ajout'],x['montee'],round(z.min(),5),round(ts[z.argmin()]*1e6,5),duration(1.2),duration(.4)])
